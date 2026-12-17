#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Generate the IG's terminology resources, intro notes and coverage page.

Reads the curated AUCDI R3 data file (pull-config.json "data"), resolves NCTS
ValueSets, and writes input/resources (NCTS copies, JSON), input/fsh (the
resources this IG creates, FSH), input/intro-notes and
input/pagecontent/coverage.md.

Usage:
  scripts/pull_terminology.py discover   # report only; network calls, writes nothing
  scripts/pull_terminology.py pull       # write the generated files
  scripts/pull_terminology.py pull --allow-expansion-failures

`pull` refuses to run while there are errors, NCTS resources not found,
referenced NCTS ValueSets that are in neither `include` nor `exclude` of
pull-config.json, or failed expansions (pass --allow-expansion-failures to
write anyway). `pin` maps canonical -> version (otherwise latest active).
Drift (outcome changes per element, resource version changes, additions and
removals against the files in input/resources) is reported, not blocking.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from aucdi_tx import data, fsh, pages  # noqa: E402
from aucdi_tx.build import build_interim, build_valueset  # noqa: E402
from aucdi_tx.ncts import Ncts, compare, expand_resource, expansion_codes, snomed_version, value_set_refs, version_key  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LABELS = {"ncts-copy": "NCTS copy (named by R3)", "exact-copy": "NCTS copy (R3 values match exactly)",
          "created": "Created (draft)", "near": "Created (draft); nearest NCTS differs",
          "transitive": "NCTS copy (referenced)"}


@dataclass
class Outcome:
    resources: dict[str, dict] = field(default_factory=dict)
    intros: dict[str, str] = field(default_factory=dict)
    coverage: str = ""
    undecided: list[str] = field(default_factory=list)
    not_found: list[str] = field(default_factory=list)
    drift: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    expansion_failed: list[str] = field(default_factory=list)  # blocks pull unless allowed
    kinds: dict[str, str] = field(default_factory=dict)  # output resource id -> provenance kind


def _cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def _previous_outcomes(text: str | None) -> dict[str, str]:
    """Outcome cell per data element ("group · element") from a previous coverage page."""
    prev = {}
    for line in (text or "").splitlines():
        cells = _cells(line) if line.startswith("|") else []
        if len(cells) >= 5 and cells[0] != "Data group" and not set(cells[0]) <= {"-", " "}:
            prev[f"{cells[0]} · {cells[1]}"] = cells[-1]
    return prev


def _versions(res_dir: Path, fsh_dir: Path | None = None) -> dict[str, str]:
    """url -> version of the resources currently in input/resources and input/fsh."""
    out = fsh.read_versions(fsh_dir) if fsh_dir else {}
    for p in sorted(res_dir.glob("*.json")):
        try:
            r = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(r, dict) and r.get("url"):
            out[r["url"]] = r.get("version")
    return out


def version_drift(previous: dict[str, str], resources: dict[str, dict]) -> list[str]:
    now = {r["url"]: r.get("version") for r in resources.values()}
    drift = [f"{u}: version {previous[u]} -> {now[u]}" for u in sorted(now)
             if u in previous and previous[u] != now[u]]
    drift += [f"{u}: added (version {now[u]})" for u in sorted(now) if u not in previous]
    drift += [f"{u}: removed (was version {previous[u]})" for u in sorted(previous) if u not in now]
    return drift


def plan(elements, ncts: Ncts, config: dict, ig: dict, today: str, expand_post=None) -> Outcome:
    out = Outcome()
    groups = data.by_resource(elements)
    pins = config.get("pin", {})

    expand_base = config.get("expandBase")
    expansions: dict[int, dict] = {}  # id(valueset) -> expansion, for displays

    def expand(vs):
        kw = {"fetch_post": expand_post} if expand_post else {}
        exp = expand_resource(vs, expand_base, **kw)
        if exp is None:
            out.expansion_failed.append(f"{vs.get('url') or vs.get('id')}: expansion on "
                                        f"{expand_base} failed; treated as intensional")
            return None
        expansions[id(vs)] = exp
        used = snomed_version(exp)
        if (vs.get("id") or "").startswith("sctau-reference-set-") and used != vs.get("version"):
            out.warnings.append(f"{vs.get('url')}: expanded with SNOMED CT-AU {used}, but the NCTS "
                                f"ValueSet is version {vs.get('version')}")
        return expansion_codes(exp)

    copy_els: dict[str, list] = {}   # output id -> elements using the copy
    copy_info: dict[str, dict] = {}  # output id -> {"named", "matched" labels, "expanded"}
    rmap, rkind = {}, {}             # element.resource -> output id / provenance kind

    def copy(rid, canonical, kind, els, referenced_by=(), expanded=None):
        found = ncts.find(canonical)
        if found is None:
            out.not_found.append(canonical)
            return None
        res, versions = found
        res = {k: v for k, v in res.items() if k != "text"}
        if kind == "ncts-copy" and res.get("id") != rid:
            out.errors.append(f"{canonical}: NCTS id {res.get('id')!r} differs from "
                              f"resource {rid!r} in the data file")
        newer = [v for v in versions if canonical in pins
                 and version_key(v) > version_key(pins[canonical])]
        if newer and f"ValueSet-{res['id']}" not in out.resources:
            out.drift.append(f"{canonical}: pinned {pins[canonical]}, NCTS has newer {', '.join(newer)}")
        stem = f"ValueSet-{res['id']}"
        if rid:
            rmap[rid], rkind[rid] = res["id"], kind
        if res["id"] in copy_els:  # same NCTS copy reached from several resources
            els = copy_els[res["id"]] + [e for e in els if e not in copy_els[res["id"]]]
            if out.kinds[res["id"]] == "ncts-copy":
                kind = "ncts-copy"
        copy_els[res["id"]] = els
        info = copy_info.setdefault(res["id"], {"named": [], "matched": [], "expanded": None})
        if rid and kind in ("ncts-copy", "exact-copy"):
            side = "named" if rkind[rid] == "ncts-copy" else "matched"
            info[side] += [e.label for e in groups[rid] if e.label not in info[side]]
        if expanded is not None:
            info["expanded"] = expanded
        expanded = info["expanded"]
        out.resources[stem] = res
        prov = pages.Provenance(kind, canonical, res.get("version"),
                                referenced_by=list(referenced_by),
                                expand_base=expand_base if expanded is not None else None,
                                expand_version=snomed_version(expanded) if expanded else None,
                                named_by=info["named"], matched_by=info["matched"])
        out.intros[stem] = pages.intro_page(res, els, prov)
        out.kinds[res["id"]] = kind
        return res

    interim = []
    for rid, els in groups.items():
        first = els[0]
        if first.kind == "ncts":
            copy(rid, first.ncts, "ncts-copy", els)
            continue
        cand = next((e.ncts for e in els if e.ncts), None)
        match, found = None, cand and ncts.find(cand)
        if cand and not found:
            out.not_found.append(cand)
        if found:
            r3 = {(c.system, c.code) for c in first.codes if c.code is not None}
            match = compare(r3, found[0], expand if expand_base else None)
            if match.kind == "exact" and any(c.code is None for c in first.codes):
                match.kind = "near"
            if match.kind == "exact":
                copy(rid, cand, "exact-copy", els, expanded=expansions.get(id(found[0])) if match.expanded else None)
                continue
        if (match and match.kind == "near" and expand_base and id(found[0]) not in expansions
                and any(k not in pages.ncts_displays(found[0])
                        for k in match.only_ncts[:pages.MAX_NCTS_ONLY_ROWS])):
            kw = {"fetch_post": expand_post} if expand_post else {}
            exp = expand_resource(found[0], expand_base, **kw)  # for NCTS displays only
            if exp is None:
                out.warnings.append(f"{cand}: expansion on {expand_base} for displays failed; "
                                    "NCTS-only rows have no display")
            else:
                expansions[id(found[0])] = exp
        res = build_valueset(rid, els, ig, match, cand)
        kind = "near" if match else "created"
        exp = expansions.get(id(found[0])) if found and match and match.expanded else None
        prov = pages.Provenance(kind, cand, found[0].get("version") if found else None,
                                match=match,
                                expand_base=expand_base if exp else None,
                                expand_version=snomed_version(exp) if exp else None,
                                ncts_resource=({**found[0], "expansion": expansions[id(found[0])]}
                                               if found and id(found[0]) in expansions
                                               else found[0] if found else None))
        out.resources[f"ValueSet-{rid}"] = res
        out.intros[f"ValueSet-{rid}"] = pages.intro_page(res, els, prov)
        out.kinds[rid] = rkind[rid] = kind
        rmap[rid] = rid
        defn = "R3 value for " + "; ".join(e.label for e in els)
        interim += [(rid, c.display, defn) for c in first.codes if c.code is None]
    if interim:
        cs = build_interim(interim, ig)
        igroups = {rid: groups[rid] for rid in dict.fromkeys(r for r, _, _ in interim)}
        titles = {rid: out.resources[f"ValueSet-{rid}"]["title"] for rid in igroups}
        out.resources["CodeSystem-aucdi-interim"] = cs
        out.intros["CodeSystem-aucdi-interim"] = pages.interim_page(cs, igroups, titles)

    # Follow value set references of copies; each must be included or excluded.
    refd: dict[str, list[str]] = {}
    queue = [r for r in out.resources.values()
             if out.kinds.get(r["id"]) in ("ncts-copy", "exact-copy")]
    while queue:
        res = queue.pop(0)
        for ref in value_set_refs(res):
            if ref in config.get("exclude", {}) or ref in {r["url"] for r in out.resources.values()}:
                continue
            if ref not in config.get("include", {}):
                if ref not in out.undecided:
                    out.undecided.append(ref)
                continue
            refd.setdefault(ref, [])
            if res["id"] not in refd[ref]:
                refd[ref].append(res["id"])
            if len(refd[ref]) == 1:
                new = copy(None, ref, "transitive", [], refd[ref])
                if new:
                    queue.append(new)
    for ref, by in refd.items():  # refresh intros with the full referrer list
        stem = next((s for s, r in out.resources.items() if r["url"] == ref), None)
        if stem:
            out.intros[stem] = pages.intro_page(out.resources[stem], [],
                                                pages.Provenance("transitive", ref, out.resources[stem].get("version"),
                                                                 referenced_by=by))

    labels = {rid: LABELS[k] for rid, k in rkind.items()}
    run = {"date": today, "nctsBase": config.get("nctsBase", ""), "source_title": config.get("sourceTitle", ""),
           "expandBase": expand_base,
           "snomedVersion": ", ".join(sorted({v for v in map(snomed_version, expansions.values()) if v}))}
    out.coverage = pages.coverage_page(elements, labels, run, rmap)
    trans = [(rid, r) for rid, k in out.kinds.items() if k == "transitive"
             for r in [out.resources[f"ValueSet-{rid}"]]]
    if trans:
        out.coverage += "\n## Referenced value sets also copied\n\n" + "\n".join(
            f"- [{pages.md_cell(r.get('title') or rid)}](ValueSet-{rid}.html)" for rid, r in trans) + "\n"
    prev = _previous_outcomes(config.get("previousCoverage"))
    for e in elements:
        now = LABELS[rkind[e.resource]] if e.kind != "none" and e.resource in rkind else e.reason or ""
        old = prev.get(f"{pages.md_cell(e.group)} · {pages.md_cell(e.element)}")
        if old is not None and old != pages.md_cell(now):
            out.drift.append(f"{e.label}: outcome was {old!r}, now {now!r}")
    return out


SPECIAL_BEGIN = "  # special-url: generated by scripts/pull_terminology.py. NCTS copies keep NCTS's URLs."
SPECIAL_END = "  # end special-url"


def set_special_urls(config_text: str, urls: list[str]) -> str:
    """Rewrite the generated special-url block under `parameters:` in sushi-config.yaml.

    special-url tells the IG Publisher that a resource's URL deliberately differs from
    this IG's canonical, which is true of every unmodified NCTS copy."""
    block = [SPECIAL_BEGIN, "  special-url:"] + [f"    - {u}" for u in sorted(urls)] + [SPECIAL_END]
    lines = config_text.rstrip("\n").split("\n")
    if SPECIAL_BEGIN in lines:
        i, j = lines.index(SPECIAL_BEGIN), lines.index(SPECIAL_END)
        lines[i:j + 1] = block if urls else []
    elif urls:
        if "parameters:" not in lines:
            lines += ["", "parameters:"]
        i = lines.index("parameters:") + 1
        while i < len(lines) and lines[i].startswith((" ", "#")) and lines[i].strip():
            i += 1
        lines[i:i] = block
    return "\n".join(lines) + "\n"


def write(outcome: Outcome, root: Path) -> None:
    """NCTS copies go to input/resources as JSON, unchanged; the resources this IG
    creates (under its own canonical) go to input/fsh as FSH."""
    res_dir, intro_dir = root / "input" / "resources", root / "input" / "intro-notes"
    fsh_dir = root / "input" / "fsh"
    for d in (res_dir, intro_dir, fsh_dir):
        d.mkdir(parents=True, exist_ok=True)
    generated = [p for p in fsh_dir.glob("*.fsh") if fsh.is_generated(p)]
    for p in [*res_dir.glob("*.json"), *intro_dir.glob("*-intro.md"), *generated]:
        p.unlink()
    for stem, r in outcome.resources.items():
        if fsh.is_created(r):
            (fsh_dir / f"{stem}.fsh").write_text(fsh.to_fsh(r), encoding="utf-8")
        else:
            (res_dir / f"{stem}.json").write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
    if any(fsh.is_created(r) for r in outcome.resources.values()):
        (fsh_dir / "aliases.fsh").write_text(fsh.ALIASES, encoding="utf-8")
    for stem, text in outcome.intros.items():
        (intro_dir / f"{stem}-intro.md").write_text(text.rstrip("\n") + "\n", encoding="utf-8")
    (root / "input" / "pagecontent" / "coverage.md").write_text(outcome.coverage, encoding="utf-8")
    cfg = root / "sushi-config.yaml"
    cfg.write_text(set_special_urls(cfg.read_text(encoding="utf-8"),
                                    [r["url"] for r in outcome.resources.values() if not fsh.is_created(r)]),
                   encoding="utf-8")


def report(out: Outcome) -> str:
    lines = ["Outcomes:"] + [f"  {LABELS[k]}: {n}" for k, n in sorted(Counter(out.kinds.values()).items())]
    for title, items in (("UNDECIDED (add to include or exclude in pull-config.json)", out.undecided),
                         ("NOT FOUND in NCTS", out.not_found), ("Drift", out.drift), ("WARNINGS", out.warnings),
                         ("EXPANSION FAILURES (pull refuses unless --allow-expansion-failures)", out.expansion_failed),
                         ("ERRORS", out.errors)):
        if items:
            lines += ["", f"{title}:"] + [f"  {i}" for i in items]
    return "\n".join(lines)


def main(argv, root: Path = ROOT, fetch=None, expand_post=None) -> int:
    if not argv or argv[0] not in ("discover", "pull"):
        print(__doc__)
        return 2
    config = json.loads((root / "pull-config.json").read_text())
    sushi = yaml.safe_load((root / "sushi-config.yaml").read_text())
    ig = {"version": sushi["version"], "publisher": sushi["publisher"]["name"]}
    source, elements = data.load(root / config["data"])
    prev = root / "input" / "pagecontent" / "coverage.md"
    config = {**config, "sourceTitle": source.get("title", ""),
              "previousCoverage": prev.read_text(encoding="utf-8") if prev.exists() else None}
    kw = {"fetch": fetch} if fetch else {}
    errors = data.validate(elements)
    out = Outcome(errors=errors) if errors else plan(
        elements, Ncts(config["nctsBase"], pins=config.get("pin"), **kw), config, ig,
        date.today().isoformat(), expand_post=expand_post)
    if not errors:
        out.drift += version_drift(_versions(root / "input" / "resources", root / "input" / "fsh"),
                                  out.resources)
    print(report(out))
    if argv[0] == "pull":
        if out.errors or out.undecided or out.not_found:
            print("\nNot writing: resolve the items above first.")
            return 1
        if out.expansion_failed and "--allow-expansion-failures" not in argv[1:]:
            print("\nNot writing: expansions failed (see above); rerun when the expansion "
                  "server is available, or pass --allow-expansion-failures.")
            return 1
        write(out, root)
        print(f"\nWrote {len(out.resources)} resources and {len(out.intros)} intros.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
