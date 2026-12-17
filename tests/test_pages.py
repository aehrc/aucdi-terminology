from aucdi_tx.data import Code, Element
from aucdi_tx.ncts import Match
from aucdi_tx.pages import Provenance, coverage_page, interim_page, intro_page, md_cell, md_quote

NCTS = "https://healthterminologies.gov.au/fhir/ValueSet/x-1"


def el(**kw):
    base = dict(group="Problem/Diagnosis", element="Status", section="4.1", page=12,
                kind="ncts", text="Status of the problem.", resource="x-1", ncts=NCTS)
    base.update(kw)
    return Element(**base)


def test_intro_ncts_copy():
    out = intro_page({"id": "x-1"}, [el()], Provenance("ncts-copy", NCTS, "1.2.0"))
    assert "## Provenance" in out
    assert f"Copied unchanged from NCTS `{NCTS}|1.2.0`." in out
    assert "AUCDI Release 3 names this NCTS ValueSet for the element(s) below." in out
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
                     Provenance("near", NCTS, "1.0", m, ncts_resource=ncts_vs))
    assert "R3 has 1 code not in NCTS; NCTS has 2 codes not in R3." in out
    assert "| System | Code | Display | In R3 | In NCTS |" in out
    assert "| SNOMED CT | 2 | Beta | yes | no |" in out
    assert "| SNOMED CT | 3 | Gamma | no | yes |" in out
    assert "| SNOMED CT | 4 |  | no | yes |" in out
    assert "Alpha" not in out.split("## Provenance")[1].split("## Used")[0]


def test_intro_intensional_and_others():
    m = Match("intensional", [], [])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=[Code("A", "1")])],
                     Provenance("near", NCTS, "1", m))
    assert "defined by rules" in out and "manual comparison" in out
    out = intro_page({"id": "x-1"}, [el()], Provenance("exact-copy", NCTS, "1"))
    assert "match this NCTS ValueSet exactly" in out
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
                    reason="No value set proposed"),
           el(element="Third", kind="examples", resource="y", ncts=None, codes=[Code("A", "1")])]
    run = {"date": "2026-12-15", "nctsBase": "https://tx/fhir", "source_title": "R3 doc",
           "expandBase": "https://onto/fhir", "snomedVersion": "20261130"}
    out = coverage_page(els, {"x-1": "NCTS copy (named by R3)", "y": "Created (draft)"}, run)
    assert "| Data group | Element | R3 kind | Section | Page | Resource | Outcome |" in out
    assert "| Problem/Diagnosis | Status | NCTS recommended | 4.1 | 12 | [x-1](ValueSet-x-1.html) | NCTS copy (named by R3) |" in out
    assert "| Problem/Diagnosis | Other | no agreed terminology | 4.1 | 12 | — | No value set proposed |" in out
    assert "| examples |" in out
    assert "Status of the problem." not in out
    assert "- NCTS copy (named by R3): 1" in out and "- Created (draft): 1" in out
    assert "- No ValueSet: 1" in out
    assert "2026-12-15" in out and "https://tx/fhir" in out and "R3 doc" in out
    assert "- Expansion server: https://onto/fhir" in out
    assert "- SNOMED CT-AU version used in expansions: 20261130" in out


def test_coverage_missing_outcome_dash():
    out = coverage_page([el()], {}, {"date": "d", "nctsBase": "b", "source_title": "s"})
    assert "- Expansion server: none" in out
    assert "| — |" in out


def test_markdown_escaping():
    assert md_cell("A | B\nC") == "A \\| B<br/>C"
    assert md_cell("a<b") == "a&lt;b"
    assert md_quote("a\n\nb") == "> a\n>\n> b"
    codes = [Code("A | B", "9")]
    m = Match("near", [("http://snomed.info/sct", "9")], [])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=codes)],
                     Provenance("near", NCTS, "1", m))
    assert "A \\| B" in out


def testncts_displays_read_expansion():
    from aucdi_tx.pages import ncts_displays
    vs = {"expansion": {"contains": [{"system": "s", "code": "1", "display": "One",
                                      "contains": [{"system": "s", "code": "2", "display": "Two"}]}]}}
    assert ncts_displays(vs) == {("s", "1"): "One", ("s", "2"): "Two"}


def test_intros_carry_no_date():
    m = Match("near", [("http://snomed.info/sct", "2")], [])
    e = el(kind="proposed", codes=[Code("B", "2")])
    for prov in (Provenance("ncts-copy", NCTS, "1"), Provenance("exact-copy", NCTS, "1"),
                 Provenance("near", NCTS, "1", m)):
        out = intro_page({"id": "x-1"}, [e], prov)
        assert " on 20" not in out and "fetched" not in out


def test_intro_merged_copy_says_both():
    a, b = el(element="Severity"), el(element="Status", kind="proposed", codes=[Code("A", "1")])
    prov = Provenance("ncts-copy", NCTS, "1", named_by=[a.label], matched_by=[b.label],
                      expand_base="http://onto", expand_version="20261130")
    out = intro_page({"id": "x-1"}, [a, b], prov).split("## Notes")[0].split("## Used")[0]
    assert "names this NCTS ValueSet for: Problem/Diagnosis · Severity." in out
    assert "R3 lists its own values for: Problem/Diagnosis · Status" in out
    assert "match this NCTS ValueSet exactly" in out
    assert "http://onto (SNOMED CT-AU 20261130)" in out


def test_code_notes_name_their_code():
    e = el(kind="proposed", notes=["elem note"],
           codes=[Code("A", "1", note="code note"), Code("Free text", note="text note")])
    out = intro_page({"id": "x-1"}, [e], Provenance("created"))
    assert "- 1 \\|A\\|: code note" in out
    assert "- \\|Free text\\|: text note" in out
    assert "- elem note" in out


def test_classification_in_provenance():
    e = el(kind="examples", codes=[Code("Doc", "11", system="http://asced")],
           classification={"system": "http://asced", "source": "ABS ASCED"})
    out = intro_page({"id": "x-1"}, [e], Provenance("created"))
    prov = out.split("## Provenance")[1].split("## ")[0]
    assert "No FHIR CodeSystem backs `http://asced`; codes taken from ABS ASCED." in prov


def test_near_from_expansion_records_snomed_version():
    m = Match("near", [("http://snomed.info/sct", "2")], [], expanded=True)
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=[Code("B", "2")])],
                     Provenance("near", NCTS, "1", m, expand_base="http://onto",
                                expand_version="20261130"))
    assert "expanding the NCTS ValueSet on http://onto (SNOMED CT-AU 20261130)" in out


def test_near_table_caps_ncts_only_rows_and_lists_text_only():
    sct = "http://snomed.info/sct"
    codes = [Code("B", "2"), Code("Free text")]
    m = Match("near", [(sct, "2")], [(sct, str(100 + i)) for i in range(25)])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=codes)],
                     Provenance("near", NCTS, "1.0", m))
    assert "R3 has 1 code not in NCTS; NCTS has 25 codes not in R3. R3 also has 1 value as text only." in out
    assert "| SNOMED CT | 2 | B | yes | no |" in out
    assert "| — | text only; interim code `x-1-free-text` | Free text | yes | no |" in out
    assert "| SNOMED CT | 119 |" in out and "| SNOMED CT | 120 |" not in out
    assert f"and 5 more — see `{NCTS}|1.0`." in out
    assert out.index("## Provenance") < out.index("| System") < out.index("## Used by")


def test_near_table_never_empty():
    m = Match("near", [], [])
    out = intro_page({"id": "x-1"}, [el(kind="proposed", codes=[Code("A", "1")])],
                     Provenance("near", NCTS, "1", m))
    assert "| System |" not in out


def test_interim_page_sections_per_valueset():
    a = el(element="Difficulty", kind="proposed", resource="diff", text="R3 TEXT A",
           notes=["element note A"],
           codes=[Code("Mild"), Code("Severe", note="severe note"), Code("Coded", "123", note="SNOMED NOTE")])
    b = el(group="Device", element="Type", kind="examples", resource="dev", text="R3 TEXT B",
           codes=[Code("Stent", note="stent note")])
    cs = {"id": "aucdi-interim"}
    out = interim_page(cs, {"diff": [a], "dev": [b]}, {"diff": "Diff title", "dev": "Dev title"})
    assert "## Provenance" in out and "draft" in out.lower()
    assert "### [Diff title](ValueSet-diff.html)" in out
    assert "### [Dev title](ValueSet-dev.html)" in out
    assert "Problem/Diagnosis · Difficulty (section 4.1, page 12)" in out
    assert "| Code | Display | Note |" in out
    assert "| diff-mild | Mild |  |" in out and "| diff-severe | Severe | severe note |" in out
    assert "| dev-stent | Stent | stent note |" in out
    diff_section = out.split("### [Diff title]")[1].split("### ")[0]
    assert "stent" not in diff_section
    for absent in ("SNOMED NOTE", "123", "element note A", "R3 TEXT"):
        assert absent not in out


def test_intro_headings_sit_below_the_page_title():
    """The IG Publisher titles resource pages with <h2>; intros must not add another."""
    a = el(codes=[Code("Other", None)], notes=["n"])
    pages = [intro_page({"id": "x-1"}, [a], Provenance("ncts-copy", NCTS, "1")),
             interim_page({"id": "aucdi-interim"}, {"x-1": [a]}, {"x-1": "X"})]
    for page in pages:
        assert "### " in page
        assert not [l for l in page.splitlines() if l.startswith("# ") or l.startswith("## ")]
