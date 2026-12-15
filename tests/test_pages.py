from aucdi_tx.data import Code, Element
from aucdi_tx.ncts import Match
from aucdi_tx.pages import Provenance, coverage_page, intro_page, md_cell, md_quote

NCTS = "https://healthterminologies.gov.au/fhir/ValueSet/x-1"


def el(**kw):
    base = dict(group="Problem/Diagnosis", element="Status", section="4.1", page=12,
                kind="ncts", text="Status of the problem.", resource="x-1", ncts=NCTS)
    base.update(kw)
    return Element(**base)


def test_intro_ncts_copy():
    out = intro_page({"id": "x-1"}, [el()],
                     Provenance("ncts-copy", NCTS, "1.2.0", fetched="2026-12-15"))
    assert "## Provenance" in out
    assert f"Copied unchanged from NCTS `{NCTS}|1.2.0` on 2026-12-15." in out
    assert "## Used by AUCDI Release 3" in out
    assert "- Problem/Diagnosis · Status (section 4.1, page 12)" in out


def test_intro_near_table():
    codes = [Code("Alpha", "1"), Code("Beta", "2")]
    e = el(kind="proposed", codes=codes)
    ncts_vs = {"compose": {"include": [{"system": "http://snomed.info/sct",
               "concept": [{"code": "1", "display": "Alpha"}, {"code": "3", "display": "Gamma"},
                           {"code": "4"}]}]}}
    m = Match("near", [("http://snomed.info/sct", "2")],
              [("http://snomed.info/sct", "3"), ("http://snomed.info/sct", "4")])
    out = intro_page({"id": "x-1"}, [e],
                     Provenance("near", NCTS, "1.0", m, "2026-12-15", ncts_resource=ncts_vs))
    assert "| Code | Display | In R3 | In NCTS |" in out
    assert "| 2 | Beta | yes | no |" in out
    assert "| 3 | Gamma | no | yes |" in out
    assert "| 4 |  | no | yes |" in out
    assert "Alpha" not in out.split("## Provenance")[1].split("## Used")[0]


def test_intro_intensional_and_others():
    m = Match("intensional", [], [])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=[Code("A", "1")])],
                     Provenance("near", NCTS, "1", m, "2026-12-15"))
    assert "defined by rules" in out and "manual comparison" in out
    out = intro_page({"id": "x-1"}, [el()], Provenance("exact-copy", NCTS, "1", fetched="d"))
    assert "match the NCTS ValueSet exactly" in out
    out = intro_page({"id": "x-1"}, [el()], Provenance("created"))
    assert "Created for AUCDI Release 3 (draft, for terminologist review)." in out
    out = intro_page({"id": "x-1"}, [el()], Provenance("transitive", referenced_by=["a", "b"]))
    assert "`a`" in out and "`b`" in out


def test_intro_notes():
    e = el(kind="proposed", notes=["elem note"], codes=[Code("A", "1", note="code note")])
    out = intro_page({"id": "x-1"}, [e], Provenance("created"))
    assert "## Notes" in out and "elem note" in out and "code note" in out


def test_intro_quotes_r3_text():
    out = intro_page({"id": "x-1"}, [el(text="line one\n\nline <b>two</b>")],
                     Provenance("created"))
    assert "> line one\n>\n> line &lt;b>two&lt;/b>" in out


def test_coverage_lists_none_elements():
    els = [el(), el(element="Other", kind="none", resource=None, ncts=None,
                    reason="No value set proposed")]
    out = coverage_page(els, {"x-1": "ncts-copy"},
                        {"date": "2026-12-15", "nctsBase": "https://tx/fhir", "source_title": "R3 doc"})
    assert "| Data group | Element | R3 says | Resource | Outcome |" in out
    assert "[x-1](ValueSet-x-1.html)" in out and "ncts-copy" in out
    assert "No value set proposed" in out
    assert "2026-12-15" in out and "https://tx/fhir" in out and "R3 doc" in out


def test_coverage_missing_outcome_dash():
    out = coverage_page([el()], {}, {"date": "d", "nctsBase": "b", "source_title": "s"})
    assert "| — |" in out


def test_markdown_escaping():
    assert md_cell("A | B\nC") == "A \\| B<br/>C"
    assert md_cell("a<b") == "a&lt;b"
    assert md_quote("a\n\nb") == "> a\n>\n> b"
    codes = [Code("A | B", "9")]
    m = Match("near", [("http://snomed.info/sct", "9")], [])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=codes)],
                     Provenance("near", NCTS, "1", m, "d"))
    assert "A \\| B" in out


def test_ncts_displays_read_expansion():
    from aucdi_tx.pages import _ncts_displays
    vs = {"expansion": {"contains": [{"system": "s", "code": "1", "display": "One",
                                      "contains": [{"system": "s", "code": "2", "display": "Two"}]}]}}
    assert _ncts_displays(vs) == {("s", "1"): "One", ("s", "2"): "Two"}
