#!/usr/bin/env python3
"""Gather the terminology resources used by the AUCDI IG.

1. Builds the AUCDI IG source (aehrc/aucdi-ig) with SUSHI, in a scratch copy
   checked out at `aucdiRef`, and takes its CodeSystems and ValueSets.
2. Walks every generated resource for terminology references (bindings,
   Coding.system, compose include/exclude system and valueSet, canonicals).
3. Resolves each reference not defined by AUCDI against the NCTS FHIR API,
   following ValueSet compose references transitively.

Usage:
  scripts/pull_terminology.py discover   # report only, writes nothing in the IG
  scripts/pull_terminology.py pull       # write input/resources + sources page
  (an optional second argument overrides aucdiRef, e.g. a branch name)

Configuration lives in pull-config.json:
  include  canonical -> note. NCTS resources agreed to be pulled in.
  exclude  canonical -> reason. Excluded canonicals are neither fetched nor
           followed.
Every NCTS resource found must be in include or exclude: `pull` refuses to
run while any is undecided, so new references come back for a decision.
  pin      canonical -> version. Otherwise the latest active version is taken
           (falling back to the latest of any status).
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "pull-config.json").read_text())
RESOURCES = ROOT / "input" / "resources"
SOURCES_PAGE = ROOT / "input" / "pagecontent" / "sources.md"

# Canonicals provided by FHIR core / THO packages: never sought in NCTS.
CORE_PREFIXES = ("http://hl7.org/fhir/", "http://terminology.hl7.org/")

# Legacy NCTS endpoint-style URLs used in some AUCDI branches, mapped to the
# NCTS canonical form.
LEGACY = re.compile(
    r"^https?://(?:www\.)?healthterminologies\.gov\.au/integration/R4/fhir/(ValueSet|CodeSystem)/(.+)$"
)


def normalise(url):
    url = url.split("|")[0]
    m = LEGACY.match(url)
    if m:
        return f"https://healthterminologies.gov.au/fhir/{m.group(1)}/{m.group(2)}", True
    return url, False


# ---------------------------------------------------------------- AUCDI build

def build_aucdi():
    repo = (ROOT / CONFIG["aucdiRepo"]).resolve()
    ref = CONFIG.get("aucdiRef", "HEAD")
    sha = subprocess.run(["git", "-C", str(repo), "rev-parse", ref],
                         check=True, capture_output=True, text=True).stdout.strip()
    work = Path(tempfile.mkdtemp(prefix="aucdi-"))
    archive = subprocess.run(["git", "-C", str(repo), "archive", sha],
                             check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", str(work)], input=archive, check=True)
    res = subprocess.run(["sushi", "build", str(work)], capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit(f"SUSHI failed on AUCDI {ref}:\n{res.stdout[-3000:]}\n{res.stderr[-2000:]}")
    gen = work / "fsh-generated" / "resources"
    resources = [json.loads(p.read_text()) for p in sorted(gen.glob("*.json"))]
    # SUSHI leaves version to the IG Publisher, which would stamp copied
    # resources with this IG's version. Fix them to the AUCDI IG version.
    m = re.search(r"^version:\s*(\S+)", (work / "sushi-config.yaml").read_text(), re.M)
    version = m.group(1) if m else None
    for r in resources:
        if r["resourceType"] in ("CodeSystem", "ValueSet") and version:
            r.setdefault("version", version)
    return resources, {"repo": repo, "ref": ref, "sha": sha, "work": work, "version": version}


# ---------------------------------------------------------- reference walking

def references(resource):
    """Yield (canonical, kind, where) for terminology references in a resource."""
    rid = f"{resource['resourceType']}/{resource.get('id')}"

    def walk(node, path):
        if isinstance(node, dict):
            b = node.get("binding")
            if isinstance(b, dict) and b.get("valueSet"):
                yield b["valueSet"], "ValueSet", f"{rid} `{node.get('path', path)}` (binding)"
            if "system" in node and isinstance(node["system"], str) and (
                    "code" in node or "concept" in node or "filter" in node
                    or path.endswith(("include", "exclude"))):
                yield node["system"], "CodeSystem", rid
            for vs in node.get("valueSet", []) if path.endswith(("include", "exclude")) else []:
                yield vs, "ValueSet", f"{rid} (compose)"
            if isinstance(node.get("valueCanonical"), str):
                yield node["valueCanonical"], None, rid
            for k, v in node.items():
                yield from walk(v, f"{path}.{k}" if path else k)
        elif isinstance(node, list):
            for item in node:
                yield from walk(item, path)

    yield from walk(resource, "")
    if resource["resourceType"] == "CodeSystem":
        for k in ("valueSet", "supplements"):
            if resource.get(k):
                yield resource[k], None, f"{rid} ({k})"


# ---------------------------------------------------------------------- NCTS

def ncts_get(path, params=None):
    url = CONFIG["nctsBase"].rstrip("/") + "/" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept": "application/fhir+json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def version_key(v):
    parts = re.split(r"[.\-]", v or "")
    return [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts]


def ncts_find(canonical, kind_hint):
    kinds = [kind_hint] if kind_hint else ["ValueSet", "CodeSystem"]
    if not kind_hint:
        if "/ValueSet/" in canonical:
            kinds = ["ValueSet"]
        elif "/CodeSystem/" in canonical:
            kinds = ["CodeSystem"]
    for kind in kinds:
        params = {"url": canonical, "_elements": "url,version,status"}
        bundle = ncts_get(kind, params)
        cands = [e["resource"] for e in bundle.get("entry", [])
                 if e.get("resource", {}).get("resourceType") == kind]
        if not cands:
            continue
        pinned = CONFIG.get("pin", {}).get(canonical)
        if pinned:
            cands = [c for c in cands if c.get("version") == pinned]
            if not cands:
                raise SystemExit(f"Pinned version {pinned} of {canonical} not in NCTS")
        active = [c for c in cands if c.get("status") == "active"] or cands
        best = max(active, key=lambda c: version_key(c.get("version")))
        full = ncts_get(f"{kind}/{best['id']}")
        return full, sorted((c.get("version") for c in cands), key=version_key)
    return None, []


def clean(resource):
    """Drop server bookkeeping; keep the content as published."""
    resource = dict(resource)
    resource.pop("meta", None)
    return resource


# ---------------------------------------------------------------------- main

def main(mode):
    aucdi, info = build_aucdi()
    by_url = {r["url"]: r for r in aucdi if r.get("url")}
    aucdi_tx = [r for r in aucdi if r["resourceType"] in ("CodeSystem", "ValueSet")]

    refs = {}          # canonical -> {"kind", "where": set, "legacy": set}
    queue = list(aucdi)
    pulled = {}        # canonical -> (resource, versions_available)
    seen = set()
    excluded, core, unresolved = {}, set(), set()

    while queue:
        res = queue.pop(0)
        for raw, kind, where in references(res):
            url, legacy = normalise(raw)
            if not url.startswith("http"):
                continue
            entry = refs.setdefault(url, {"kind": kind, "where": set(), "legacy": set()})
            entry["kind"] = entry["kind"] or kind
            entry["where"].add(where)
            if legacy:
                entry["legacy"].add(raw)
            if url in seen:
                continue
            seen.add(url)
            if url in by_url:
                continue
            if url in CONFIG.get("exclude", {}):
                excluded[url] = CONFIG["exclude"][url]
                continue
            if url.startswith(CORE_PREFIXES):
                core.add(url)
                continue
            if kind is None and "/ValueSet/" not in url and "/CodeSystem/" not in url:
                continue  # canonical to something other than terminology
            found, versions = ncts_find(url, kind)
            if found is None:
                unresolved.add(url)
                continue
            pulled[url] = (found, versions)
            queue.append(found)

    candidates = pulled
    pulled = {u: v for u, v in candidates.items() if u in CONFIG.get("include", {})}
    undecided = {u: v for u, v in candidates.items() if u not in pulled}

    # ----------------------------------------------------------- report
    print(f"AUCDI {info['ref']} @ {info['sha'][:10]}\n")
    print("From AUCDI:")
    for r in aucdi_tx:
        print(f"  {r['resourceType']:10} {r['url']}")
    for label, group in (("From NCTS (included):", pulled),
                         ("From NCTS (UNDECIDED: add to include or exclude in pull-config.json):", undecided)):
        if not group:
            continue
        print("\n" + label)
        for url, (r, versions) in group.items():
            size = len(json.dumps(r.get("compose") or r.get("concept") or []))
            print(f"  {r['resourceType']:10} {url}|{r.get('version')}  [{r.get('status')}] "
                  f"{r.get('title') or r.get('name')}  (available: {', '.join(versions)}; definition {size} bytes)")
            for w in sorted(refs[url]["where"]):
                print(f"               <- {w}")
    print("\nExcluded by config:")
    for url, why in excluded.items():
        print(f"  {url}  ({why})")
    if core:
        print("\nProvided by FHIR core / THO (not pulled):")
        for url in sorted(core):
            print(f"  {url}")
    if unresolved:
        print("\nNOT FOUND in NCTS:")
        for url in sorted(unresolved):
            print(f"  {url}")
            for w in sorted(refs[url]["where"]):
                print(f"      <- {w}")
    legacy = {u: e["legacy"] for u, e in refs.items() if e["legacy"]}
    if legacy:
        print("\nLegacy NCTS URLs normalised:")
        for u, raws in legacy.items():
            print(f"  {', '.join(sorted(raws))} -> {u}")

    shutil.rmtree(info["work"], ignore_errors=True)
    if mode != "pull":
        return
    if undecided:
        sys.exit("\nNot pulling: decide on the UNDECIDED NCTS resources above first.")

    # ------------------------------------------------------------ write
    RESOURCES.mkdir(parents=True, exist_ok=True)
    for old in RESOURCES.glob("*.json"):
        old.unlink()
    for r in aucdi_tx:
        (RESOURCES / f"{r['resourceType']}-{r['id']}.json").write_text(json.dumps(r, indent=2) + "\n")
    for url, (r, _) in pulled.items():
        r = clean(r)
        (RESOURCES / f"{r['resourceType']}-{r['id']}.json").write_text(json.dumps(r, indent=2) + "\n")

    lines = [
        "This page is generated by `scripts/pull_terminology.py`; do not edit it by hand.",
        "",
        f"AUCDI source: [aehrc/aucdi-ig](https://github.com/aehrc/aucdi-ig) at `{info['ref']}` "
        f"(commit `{info['sha'][:10]}`, AUCDI IG version {info['version']}).",
        f"NCTS source: `{CONFIG['nctsBase']}`.",
        "",
        "### Resources included",
        "",
        "| Resource | Canonical | Version | Source | Referenced from |",
        "|---|---|---|---|---|",
    ]
    for r in aucdi_tx:
        lines.append(f"| [{r.get('title') or r.get('name')}]({r['resourceType']}-{r['id']}.html) | "
                     f"`{r['url']}` | {r.get('version', '')} | AUCDI | "
                     + "<br/>".join(sorted(refs.get(r["url"], {}).get("where", []))) + " |")
    for url, (r, _) in pulled.items():
        lines.append(f"| [{r.get('title') or r.get('name')}]({r['resourceType']}-{r['id']}.html) | `{url}` | "
                     f"{r.get('version')} | NCTS | " + "<br/>".join(sorted(refs[url]["where"])) + " |")
    lines += ["", "### Referenced but not included", "", "| Canonical | Reason |", "|---|---|"]
    for url, why in excluded.items():
        lines.append(f"| `{url}` | {why} |")
    for url in sorted(core):
        lines.append(f"| `{url}` | Provided by FHIR core / THO |")
    for url in sorted(unresolved):
        lines.append(f"| `{url}` | Not found in NCTS |")
    SOURCES_PAGE.write_text("\n".join(lines) + "\n")
    print(f"\nWrote {len(aucdi_tx) + len(pulled)} resources to {RESOURCES}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "discover"
    if mode not in ("discover", "pull"):
        sys.exit(__doc__)
    if len(sys.argv) > 2:
        CONFIG["aucdiRef"] = sys.argv[2]
    main(mode)
