"""Markdown intro notes and coverage page for the AUCDI R3 terminology IG."""
from __future__ import annotations

from dataclasses import dataclass, field

from .data import Element, code_note
from .ncts import Match

INTERIM_PAGE = "CodeSystem-aucdi-interim.html"


@dataclass
class Provenance:
    kind: str  # ncts-copy | exact-copy | created | near | transitive | interim
    ncts_url: str | None = None
    ncts_version: str | None = None
    match: Match | None = None
    referenced_by: list[str] = field(default_factory=list)
    ncts_resource: dict | None = None
    expand_version: str | None = None
    expand_base: str | None = None  # set when matched by expanding the NCTS ValueSet
    named_by: list[str] = field(default_factory=list)    # copies: elements naming the NCTS ValueSet
    matched_by: list[str] = field(default_factory=list)  # copies: elements whose values match exactly


def _esc(s: str) -> str:
    return s.replace("<", "&lt;")


def md_cell(s: str) -> str:
    s = _esc(str(s)).replace("|", "\\|")
    return s.replace("\r\n", "\n").replace("\n", "<br/>")


def md_quote(s: str) -> str:
    lines = _esc(s).replace("\r\n", "\n").split("\n")
    return "\n".join(f"> {ln}" if ln.strip() else ">" for ln in lines)


def _ncts_ref(prov: Provenance) -> str:
    ref = prov.ncts_url or ""
    if prov.ncts_version:
        ref += f"|{prov.ncts_version}"
    return f"`{ref}`"


def _ncts_displays(vs: dict | None) -> dict[tuple, str]:
    out = {}

    def walk(items):
        for c in items:
            if c.get("display"):
                out[(c.get("system"), c["code"])] = c["display"]
            walk(c.get("contains", []))
    walk(((vs or {}).get("expansion") or {}).get("contains", []))
    for inc in ((vs or {}).get("compose") or {}).get("include", []):
        for c in inc.get("concept", []):
            if c.get("display"):
                out[(inc.get("system"), c["code"])] = c["display"]
    return out


def _near_table(elements: list[Element], prov: Provenance) -> str:
    m = prov.match
    if m.kind == "intensional":
        return ("The NCTS candidate is defined by rules (filters or other value sets), so "
                "its contents need manual comparison with the R3 list.")
    displays = _ncts_displays(prov.ncts_resource)
    for e in elements:
        for c in e.codes:
            if c.code is not None:
                displays[(c.system, c.code)] = c.display
    rows = [("R3 only", s, c) for s, c in m.only_r3] + [("NCTS only", s, c) for s, c in m.only_ncts]
    lines = ["The nearest NCTS ValueSet differs from the R3 list (differences only):", "",
             "| Code | Display | In R3 | In NCTS |", "| --- | --- | --- | --- |"]
    for side, system, code in rows:
        r3, ncts = ("yes", "no") if side == "R3 only" else ("no", "yes")
        lines.append(f"| {md_cell(code)} | {md_cell(displays.get((system, code), ''))} | {r3} | {ncts} |")
    return "\n".join(lines)


def _expanded(prov: Provenance) -> str:
    if not prov.expand_base:
        return ""
    text = f" Matched by expanding the NCTS ValueSet on {prov.expand_base}"
    if prov.expand_version:
        text += f" (SNOMED CT-AU {prov.expand_version})"
    return text + "."


def _classification(elements: list[Element]) -> str:
    cls = next((e.classification for e in elements if e.classification), None)
    if not cls:
        return ""
    return f"\n\nNo FHIR CodeSystem backs `{cls['system']}`; codes taken from {_esc(cls['source'])}."


def _provenance(elements: list[Element], prov: Provenance) -> str:
    k, cls = prov.kind, _classification(elements)
    ref = _ncts_ref(prov)
    if k in ("ncts-copy", "exact-copy") and prov.named_by and prov.matched_by:
        return (f"Copied unchanged from NCTS {ref}. AUCDI Release 3 names this NCTS ValueSet "
                f"for: {_esc('; '.join(prov.named_by))}. R3 lists its own values for: "
                f"{_esc('; '.join(prov.matched_by))}; these match this NCTS ValueSet exactly."
                + _expanded(prov) + cls)
    if k == "ncts-copy":
        return (f"Copied unchanged from NCTS {ref}. AUCDI Release 3 names this NCTS ValueSet "
                "for the element(s) below." + cls)
    if k == "exact-copy":
        return (f"Copied unchanged from NCTS {ref}. R3 lists its own values for the element(s) "
                "below; they match this NCTS ValueSet exactly, so it is copied instead of "
                "creating a draft ValueSet." + _expanded(prov) + cls)
    if k == "created":
        return "Created for AUCDI Release 3 (draft, for terminologist review)." + cls
    if k == "near":
        head = ("Created for AUCDI Release 3 (draft, for terminologist review). "
                f"The nearest NCTS candidate is {ref}.")
        if prov.expand_base:
            head += (" Its codes were obtained by expanding the NCTS ValueSet on "
                     f"{prov.expand_base}")
            if prov.expand_version:
                head += f" (SNOMED CT-AU {prov.expand_version})"
            head += "."
        return head + cls + "\n\n" + _near_table(elements, prov)
    if k == "transitive":
        names = ", ".join(f"`{r}`" for r in prov.referenced_by)
        return f"Copied from NCTS because it is referenced by {names}."
    if k == "interim":
        return ("Created for AUCDI Release 3 (draft, for terminologist review). "
                f"Values without a SNOMED CT code are held in the "
                f"[interim CodeSystem]({INTERIM_PAGE}).")
    raise ValueError(f"unknown provenance kind {k!r}")


def intro_page(resource: dict, elements: list[Element], prov: Provenance) -> str:
    out = ["## Provenance", "", _provenance(elements, prov), ""]
    notes = []
    for e in elements:
        notes += e.notes
        notes += [code_note(c) for c in e.codes if c.note]
    notes = list(dict.fromkeys(notes))
    if notes:
        out += ["## Notes", ""] + [f"- {md_cell(n)}" for n in notes] + [""]
    out += ["## Used by AUCDI Release 3", ""]
    out += [f"- {_esc(e.label)} (section {e.section}, page {e.page})" for e in elements]
    out += ["", "## R3 text", ""]
    for e in elements:
        out += [f"**{_esc(e.label)}**", "", md_quote(e.text), ""]
    return "\n".join(out)


def coverage_page(elements: list[Element], outcome_by_resource: dict[str, str],
                  run: dict, stems: dict[str, str] | None = None) -> str:
    out = ["| Data group | Element | R3 says | Resource | Outcome |",
           "| --- | --- | --- | --- | --- |"]
    for e in elements:
        if e.kind == "none" or not e.resource:
            res, outcome = "—", md_cell(e.reason or "")
        else:
            res = f"[{md_cell(e.resource)}](ValueSet-{(stems or {}).get(e.resource, e.resource)}.html)"
            outcome = md_cell(outcome_by_resource.get(e.resource, "—"))
        out.append(f"| {md_cell(e.group)} | {md_cell(e.element)} | {md_cell(e.text)} "
                   f"| {res} | {outcome} |")
    out += ["", "## Run details", "",
            f"- Date: {run['date']}",
            f"- NCTS server: {run['nctsBase']}",
            f"- Source: {run['source_title']}"]
    if any(c.code is None for e in elements for c in e.codes):
        out += ["", f"Values without a SNOMED CT code are held in the "
                    f"[interim CodeSystem]({INTERIM_PAGE})."]
    return "\n".join(out) + "\n"
