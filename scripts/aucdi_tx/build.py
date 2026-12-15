"""Build draft ValueSets and the interim CodeSystem for AUCDI R3."""
from __future__ import annotations

from .data import SNOMED, Element, code_note, interim_code
from .ncts import Match

CANONICAL = "http://aucdi.au/fhir/terminology"
INTERIM_URL = CANONICAL + "/CodeSystem/aucdi-interim"
SCT_AU = "http://snomed.info/sct/32506021000036107"


# The IG Publisher cannot put a description over 32767 characters in a spreadsheet cell.
MAX_NOTES_CHARS = 3000


MAX_LISTED_CODES = 20


def _fmt(items) -> str:
    shown = ", ".join(f"{s}|{c}" for s, c in items[:MAX_LISTED_CODES]) or "none"
    if len(items) > MAX_LISTED_CODES:
        shown += f" and {len(items) - MAX_LISTED_CODES} more (see the introduction page)"
    return shown


def describe(elements: list[Element], match: Match | None = None,
             ncts_ref: str | None = None) -> str:
    lines = ["Draft ValueSet created for AUCDI Release 3 for terminologist review.", ""]
    used = "; ".join(f"{e.label} (section {e.section}, page {e.page})" for e in elements)
    lines.append(f"Used by: {used}")
    notes: list[str] = []
    for e in elements:
        for c in e.codes:
            if c.note and code_note(c) not in notes:
                notes.append(code_note(c))
        for n in e.notes:
            if n not in notes:
                notes.append(n)
    if notes:
        lines.append("")
        kept, size = [], 0
        for n in notes:
            if size + len(n) > MAX_NOTES_CHARS and kept:
                break
            kept.append(n)
            size += len(n)
        lines += [f"* {n}" for n in kept]
        if len(kept) < len(notes):
            lines.append(f"* {len(notes) - len(kept)} further notes are on the "
                         "introduction page for this ValueSet.")
    if match is not None and match.kind == "near":
        lines += ["", f"Nearly matches NCTS `{ncts_ref}`: only in R3: "
                      f"{_fmt(match.only_r3)}; only in NCTS: {_fmt(match.only_ncts)}"]
    elif match is not None and match.kind == "intensional":
        lines += ["", f"Candidate NCTS match `{ncts_ref}` has a compose that cannot be "
                      "enumerated; needs manual comparison."]
    cls = next((e.classification for e in elements if e.classification), None)
    if cls:
        lines += ["", f"No FHIR CodeSystem backs `{cls['system']}`; "
                      f"codes taken from {cls['source']}."]
    return "\n".join(lines)


def build_valueset(resource_id: str, elements: list[Element], ig: dict,
                   match: Match | None = None, ncts_ref: str | None = None) -> dict:
    first = elements[0]
    includes: dict[str, dict] = {}
    for c in first.codes:
        if c.code is None:
            system, code = INTERIM_URL, interim_code(resource_id, c.display)
        else:
            system, code = c.system, c.code
        inc = includes.setdefault(system, {"system": system, "concept": []})
        if system == SNOMED:
            inc["version"] = SCT_AU
        inc["concept"].append({"code": code, "display": c.display})
    return {
        "resourceType": "ValueSet",
        "id": resource_id,
        "url": f"{CANONICAL}/ValueSet/{resource_id}",
        "version": ig["version"],
        "name": "".join(p.capitalize() for p in resource_id.split("-")),
        "title": f"{first.group} {first.element}",
        "status": "draft",
        "experimental": False,
        "publisher": ig["publisher"],
        "description": describe(elements, match, ncts_ref),
        "compose": {"include": list(includes.values())},
    }


def build_interim(values: list[tuple[str, str, str]], ig: dict) -> dict:
    """values: (resource id, display, definition) per interim value."""
    concepts = {interim_code(r, d): (d, defn) for r, d, defn in values}
    return {
        "resourceType": "CodeSystem",
        "id": "aucdi-interim",
        "url": INTERIM_URL,
        "version": ig["version"],
        "name": "AucdiInterim",
        "title": "AUCDI interim codes",
        "status": "draft",
        "experimental": False,
        "publisher": ig["publisher"],
        "description": "Interim codes for AUCDI Release 3 values that have no "
                       "SNOMED CT code yet. Draft for terminologist review.",
        "content": "complete",
        "caseSensitive": True,
        "concept": [{"code": c, "display": concepts[c][0], "definition": concepts[c][1]}
                    for c in sorted(concepts)],
    }
