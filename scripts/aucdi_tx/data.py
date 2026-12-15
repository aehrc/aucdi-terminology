"""Data file schema, loader and validator for the AUCDI R3 element list."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

SNOMED = "http://snomed.info/sct"
KINDS = {"ncts", "proposed", "examples", "none"}
CREATED_KINDS = {"proposed", "examples"}


@dataclass(frozen=True)
class Code:
    display: str
    code: str | None = None  # None => interim value
    system: str = SNOMED
    note: str | None = None


@dataclass
class Element:
    group: str
    element: str
    section: str
    page: int
    kind: str
    text: str
    resource: str | None = None
    ncts: str | None = None
    codes: list[Code] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    classification: dict | None = None  # {"system": str, "source": str}
    reason: str | None = None

    @property
    def label(self) -> str:
        return f"{self.group} · {self.element}"


def code_note(c: Code) -> str:
    """A code-level note prefixed with the value it is about."""
    head = f"{c.code} |{c.display}|" if c.code is not None else f"|{c.display}|"
    return f"{head}: {c.note}"


def interim_code(resource_id: str, display: str) -> str:
    """Code given in the interim CodeSystem to a value R3 prints without a valid code."""
    slug = re.sub(r"[^a-z0-9]+", "-", display.lower()).strip("-")
    return f"{resource_id}-{slug}"


def _code(raw: dict) -> Code:
    raw = dict(raw)
    if raw.get("code") is not None:
        raw["code"] = str(raw["code"])
    return Code(**raw)


def load(path: Path) -> tuple[dict, list[Element]]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    elements = []
    for raw in data.get("elements") or []:
        raw = dict(raw)
        raw["codes"] = [_code(c) for c in raw.get("codes") or []]
        raw["notes"] = list(raw.get("notes") or [])
        raw["section"] = str(raw["section"])
        if raw.get("kind") == "ncts" and not raw.get("resource") and raw.get("ncts"):
            raw["resource"] = raw["ncts"].rstrip("/").rsplit("/", 1)[-1]
        try:
            elements.append(Element(**raw))
        except TypeError as exc:
            raise SystemExit(f"{raw.get('group')} · {raw.get('element')}: {exc}") from exc
    return data.get("source") or {}, elements


def validate(elements: list[Element]) -> list[str]:
    errors: list[str] = []
    for e in elements:
        who = e.label
        if e.kind not in KINDS:
            errors.append(f"{who}: unknown kind {e.kind!r}")
            continue
        if e.kind == "ncts" and not e.ncts:
            errors.append(f"{who}: kind ncts requires ncts canonical")
        if e.kind in CREATED_KINDS:
            if not e.resource:
                errors.append(f"{who}: kind {e.kind} requires resource")
            if not e.codes:
                errors.append(f"{who}: kind {e.kind} requires codes")
        if e.kind == "none" and not e.reason:
            errors.append(f"{who}: kind none requires reason")
        for c in e.codes:
            if c.system == SNOMED and c.code is not None and not c.code.isdigit():
                errors.append(f"{who}: SNOMED code {c.code!r} is not all digits")
        if e.classification and any(
            c.system == SNOMED for c in e.codes
        ):
            errors.append(
                f"{who}: classification {e.classification.get('system')} "
                "set but codes use the default SNOMED system"
            )

        if e.kind in CREATED_KINDS and e.resource:
            seen: dict[str, str] = {}
            for c in e.codes:
                if c.code is None:
                    code = interim_code(e.resource, c.display)
                    if code in seen:
                        errors.append(f"{who}: interim values {seen[code]!r} and {c.display!r} "
                                      f"both get code {code}")
                    seen[code] = c.display

    created: dict[str, list[Element]] = {}
    for e in elements:
        if e.kind in CREATED_KINDS and e.resource:
            created.setdefault(e.resource, []).append(e)
    for res, group in created.items():
        first = group[0]
        for other in group[1:]:
            if other.codes != first.codes:
                errors.append(
                    f"resource {res}: codes differ between {first.label} "
                    f"and {other.label}"
                )
    for e in elements:
        if e.kind == "ncts" and e.resource in created:
            errors.append(
                f"{e.label}: ncts resource {e.resource} conflicts with created "
                f"resource from {created[e.resource][0].label}"
            )
    return errors


def by_resource(elements: list[Element]) -> dict[str, list[Element]]:
    out: dict[str, list[Element]] = {}
    for e in elements:
        if e.kind != "none" and e.resource:
            out.setdefault(e.resource, []).append(e)
    return out
