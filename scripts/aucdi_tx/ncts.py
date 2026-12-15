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


@dataclass
class Match:
    kind: str  # "exact" | "near" | "intensional"
    only_r3: list
    only_ncts: list


def compare(r3: set[tuple[str, str]], vs: dict) -> Match:
    ncts = compose_codes(vs)
    if ncts is None:
        return Match("intensional", [], [])
    only_r3, only_ncts = sorted(r3 - ncts), sorted(ncts - r3)
    return Match("exact" if not only_r3 and not only_ncts else "near", only_r3, only_ncts)


def value_set_refs(vs: dict) -> list[str]:
    compose = vs.get("compose") or {}
    refs = []
    for part in ("include", "exclude"):
        for inc in compose.get(part, []):
            for ref in inc.get("valueSet", []):
                url = normalise(ref)[0]
                if url not in refs:
                    refs.append(url)
    return refs
