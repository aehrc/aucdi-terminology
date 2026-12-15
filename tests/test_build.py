from aucdi_tx.build import (CANONICAL, INTERIM_URL, SCT_AU, build_interim,
                            build_valueset, describe, interim_code)
from aucdi_tx.data import SNOMED, Code, Element
from aucdi_tx.ncts import Match

IG = {"version": "0.1.0", "publisher": "Test Publisher"}


def el(codes, **kw):
    base = dict(group="Problem/Diagnosis", element="Status", section="4.1", page=12,
                kind="proposed", text="t", resource="problem-diagnosis-status", codes=codes)
    base.update(kw)
    return Element(**base)


def test_interim_code_slug():
    assert interim_code("functional-ability", "Partially able (with help)") == \
        "functional-ability-partially-able-with-help"


def test_build_valueset_snomed():
    e = el([Code("Active", "55561003"), Code("Inactive", "73425007", note="Inactive is not a clinical status")])
    vs = build_valueset("problem-diagnosis-status", [e], IG)
    assert vs["resourceType"] == "ValueSet"
    assert vs["url"] == f"{CANONICAL}/ValueSet/problem-diagnosis-status"
    assert vs["status"] == "draft" and vs["version"] == "0.1.0"
    assert vs["experimental"] is False and vs["publisher"] == "Test Publisher"
    assert vs["name"] == "ProblemDiagnosisStatus"
    assert vs["title"] == "Problem/Diagnosis Status"
    inc = vs["compose"]["include"]
    assert len(inc) == 1 and inc[0]["system"] == SNOMED and inc[0]["version"] == SCT_AU
    assert [c["display"] for c in inc[0]["concept"]] == ["Active", "Inactive"]
    assert "date" not in vs


def test_build_valueset_mixed_systems():
    e = el([Code("Active", "55561003"), Code("Partly (help)"),
            Code("Z99", "Z99", system="http://icd")],
           classification={"system": "http://icd", "source": "ICD-10-AM"})
    vs = build_valueset("r", [e], IG)
    inc = vs["compose"]["include"]
    assert [i["system"] for i in inc] == [SNOMED, INTERIM_URL, "http://icd"]
    assert inc[1]["concept"] == [{"code": "r-partly-help", "display": "Partly (help)"}]
    assert "version" not in inc[1] and "version" not in inc[2]


def test_describe_notes_and_near():
    e = el([Code("Inactive", "73425007", note="Inactive is not a clinical status")],
           notes=["Element note"])
    m = Match("near", only_r3=[(SNOMED, "1")], only_ncts=[(SNOMED, "2")])
    d = describe([e], m, "https://x/ValueSet/y")
    assert "Draft ValueSet created for AUCDI Release 3" in d
    assert "Problem/Diagnosis · Status" in d and "4.1" in d and "12" in d
    assert "Inactive is not a clinical status" in d and "Element note" in d
    assert "Nearly matches NCTS `https://x/ValueSet/y`" in d
    assert "only in R3: " + SNOMED + "|1" in d and "only in NCTS: " + SNOMED + "|2" in d


def test_describe_intensional_and_classification():
    e = el([Code("Z99", "Z99", system="http://icd")],
           classification={"system": "http://icd", "source": "ICD-10-AM"})
    d = describe([e], Match("intensional", [], []), "u")
    assert "manual comparison" in d
    assert "No FHIR CodeSystem backs `http://icd`; codes taken from ICD-10-AM." in d


def test_build_interim_dedup_sorted():
    cs = build_interim([("r", "B one", "R3 value for G · E"), ("r", "A two", "R3 value for G · E"),
                        ("r", "B one", "R3 value for G · E")], IG)
    assert cs["id"] == "aucdi-interim" and cs["url"] == INTERIM_URL
    assert cs["status"] == "draft" and cs["content"] == "complete"
    assert cs["caseSensitive"] is True and cs["version"] == "0.1.0"
    assert [c["code"] for c in cs["concept"]] == ["r-a-two", "r-b-one"]
    assert cs["concept"][0] == {"code": "r-a-two", "display": "A two", "definition": "R3 value for G · E"}


def test_describe_caps_notes_to_stay_under_spreadsheet_cell_limit():
    codes = [Code(f"v{i}", str(i), note="n" * 200 + str(i)) for i in range(500)]
    d = describe([el(codes)])
    assert len(d) < 6000
    assert "further notes are on the introduction page" in d
    assert "n" * 200 + "0" in d


def test_describe_caps_near_match_code_lists():
    m = Match("near", only_r3=[], only_ncts=[(SNOMED, str(i)) for i in range(2000)])
    d = describe([el([Code("A", "1")])], m, "u")
    assert len(d) < 6000 and "and 1980 more (see the introduction page)" in d


def test_describe_code_notes_name_their_code():
    e = el([Code("Inactive", "73425007", note="not a status"), Code("Free", note="text only")])
    d = describe([e])
    assert "* 73425007 |Inactive|: not a status" in d
    assert "* |Free|: text only" in d
