"""NCTS FHIR client and comparison of R3 code lists with NCTS ValueSets."""
import json
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Callable

LEGACY = re.compile(
    r"^https?://(?:www\.)?healthterminologies\.gov\.au/integration/R4/fhir/(ValueSet|CodeSystem)/(.+)$"
)


def normalise(url):
    url = url.split("|")[0]
    m = LEGACY.match(url)
    if m:
        return f"https://healthterminologies.gov.au/fhir/{m.group(1)}/{m.group(2)}", True
    return url, False


def version_key(v):
    parts = re.split(r"[.\-]", v or "")
    return [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts]


def http_get_json(url):
    req = urllib.request.Request(url, headers={"Accept": "application/fhir+json",
                                                "User-Agent": "aucdi-terminology-pipeline"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


class Ncts:
    def __init__(self, base: str, fetch: Callable[[str], dict] = http_get_json,
                 pins: dict[str, str] | None = None):
        self.base = base.rstrip("/")
        self.fetch = fetch
        self.pins = pins or {}
        self._cache = {}

    def find(self, canonical: str, kind: str = "ValueSet") -> tuple[dict, list[str]] | None:
        key = (kind, canonical)
        if key not in self._cache:
            self._cache[key] = self._find(canonical, kind)
        return self._cache[key]

    def _find(self, canonical, kind):
        bundle = self.fetch(f"{self.base}/{kind}?url={urllib.parse.quote(canonical, safe='')}")
        if any(link.get("relation") == "next" for link in bundle.get("link", [])):
            raise SystemExit(f"NCTS search for {canonical} returned more than one page "
                             "(Bundle has a next link); paging is not supported")
        cands = [e["resource"] for e in bundle.get("entry", [])
                 if e.get("resource", {}).get("resourceType") == kind]
        if not cands:
            return None
        versions = sorted((c.get("version") for c in cands), key=version_key)
        pinned = self.pins.get(canonical)
        if pinned:
            cands = [c for c in cands if c.get("version") == pinned]
            if not cands:
                raise SystemExit(f"Pinned version {pinned} of {canonical} not in NCTS")
        active = [c for c in cands if c.get("status") == "active"] or cands
        best = max(active, key=lambda c: version_key(c.get("version")))
        full = dict(self.fetch(f"{self.base}/{kind}/{best['id']}"))
        full.pop("meta", None)
        return full, versions


def compose_codes(vs: dict) -> set[tuple[str, str]] | None:
    """(system, code) pairs of an enumerated ValueSet; None if not enumerated."""
    compose = vs.get("compose") or {}
    if compose.get("exclude"):
        return None
    includes = compose.get("include") or []
    if not includes:
        return None
    codes = set()
    for inc in includes:
        if inc.get("filter") or inc.get("valueSet") or not inc.get("concept"):
            return None
        for c in inc.get("concept", []):
            codes.add((inc.get("system"), c["code"]))
    return codes


SNOMED_AU_VERSION = "http://snomed.info/sct|http://snomed.info/sct/32506021000036107"


def http_post_json(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/fhir+json",
                                          "Accept": "application/fhir+json",
                                          "User-Agent": "aucdi-terminology-pipeline"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def expand_resource(vs: dict, base: str, fetch_post=http_post_json) -> dict | None:
    """Expand a ValueSet on a terminology server; the expansion element, or None on failure."""
    body = {"resourceType": "Parameters", "parameter": [
        {"name": "valueSet", "resource": vs},
        {"name": "system-version", "valueUri": SNOMED_AU_VERSION}]}
    try:
        res = fetch_post(f"{base.rstrip('/')}/ValueSet/$expand", body)
    except Exception:
        return None
    if not isinstance(res, dict) or res.get("resourceType") == "OperationOutcome":
        return None
    exp = res.get("expansion")
    if not isinstance(exp, dict):
        return None
    if exp.get("offset"):
        return None  # a later page, not the whole expansion
    if exp.get("total") is not None and exp["total"] > _count(exp.get("contains", [])):
        return None  # truncated: classification would rest on partial data
    return exp


def _count(items) -> int:
    return sum(1 for c in items if c.get("code") is not None) + sum(
        _count(c.get("contains", [])) for c in items)


def snomed_version(expansion: dict) -> str | None:
    """Version of the SNOMED CT edition used, from expansion.parameter used-codesystem."""
    for p in expansion.get("parameter", []):
        v = p.get("valueUri") or ""
        if p.get("name") == "used-codesystem" and v.startswith("http://snomed.info/sct|"):
            return v.split("|", 1)[1].split("/version/")[-1]
    return None


def expansion_codes(expansion: dict) -> set[tuple[str, str]]:
    codes = set()

    def walk(items):
        for c in items:
            if c.get("code") is not None and not c.get("abstract"):
                codes.add((c.get("system"), c["code"]))
            walk(c.get("contains", []))
    walk(expansion.get("contains", []))
    return codes


def expand_codes(vs: dict, base: str, fetch_post=http_post_json) -> set[tuple[str, str]] | None:
    """(system, code) pairs from expanding vs on the server at base; None on failure."""
    exp = expand_resource(vs, base, fetch_post)
    return None if exp is None else expansion_codes(exp)


@dataclass
class Match:
    kind: str  # "exact" | "near" | "intensional"
    only_r3: list
    only_ncts: list
    expanded: bool = False  # NCTS codes came from a server expansion


def compare(r3: set[tuple[str, str]], vs: dict, expand=None) -> Match:
    ncts, expanded = compose_codes(vs), False
    if ncts is None and expand is not None:
        ncts, expanded = expand(vs), True
    if ncts is None:
        return Match("intensional", [], [])
    only_r3, only_ncts = sorted(r3 - ncts), sorted(ncts - r3)
    return Match("exact" if not only_r3 and not only_ncts else "near", only_r3, only_ncts, expanded)


def value_set_refs(vs: dict) -> list[str]:
    compose = vs.get("compose") or {}
    refs = []
    for part in ("include", "exclude"):
        for inc in compose.get(part, []):
            for ref in inc.get("valueSet", []):
                url = normalise(ref)[0]
                if "?fhir_vs" in url:  # implicit code-system ValueSet: never copied
                    continue
                if url not in refs:
                    refs.append(url)
    return refs
