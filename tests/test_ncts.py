import json
from pathlib import Path
from urllib.parse import quote

import pytest

from aucdi_tx.data import SNOMED
from aucdi_tx.ncts import Match, Ncts, compare, compose_codes, value_set_refs

FIX = Path(__file__).parent / "fixtures" / "ncts"
BASE = "http://ncts.test/fhir"
CANON = "https://healthterminologies.gov.au/fhir/ValueSet/test-vs"


def load(name):
    return json.loads((FIX / name).read_text())


def fake_fetch(url):
    routes = {
        f"{BASE}/ValueSet?url={quote(CANON, safe='')}": "search-test-vs.json",
        f"{BASE}/ValueSet/a": "vs-a.json",
        f"{BASE}/ValueSet/b": "vs-b.json",
        f"{BASE}/ValueSet/c": "vs-c.json",
    }
    return load(routes.get(url, "search-empty.json"))


def test_find_prefers_latest_active_and_pin():
    res, versions = Ncts(BASE, fetch=fake_fetch).find(CANON)
    assert res["version"] == "1.1.0"
    assert "meta" not in res
    assert versions == ["1.0.0", "1.1.0", "2.0.0"]
    res, _ = Ncts(BASE, fetch=fake_fetch, pins={CANON: "1.0.0"}).find(CANON)
    assert res["version"] == "1.0.0"
    assert _ == ["1.0.0", "1.1.0", "2.0.0"]
    with pytest.raises(SystemExit):
        Ncts(BASE, fetch=fake_fetch, pins={CANON: "9.9"}).find(CANON)


def test_find_missing_returns_none():
    assert Ncts(BASE, fetch=fake_fetch).find("http://nope/ValueSet/x") is None


def test_find_caches():
    calls = []

    def f(url):
        calls.append(url)
        return fake_fetch(url)

    n = Ncts(BASE, fetch=f)
    n.find(CANON)
    n.find(CANON)
    assert len(calls) == 2


def test_compose_codes_enumerated_and_intensional():
    assert compose_codes(load("vs-alcohol.json")) == {
        (SNOMED, c) for c in ("783261004", "219006", "82581004", "228276006")}
    assert compose_codes(load("vs-intensional.json")) is None
    assert compose_codes(load("vs-refs.json")) is None
    assert compose_codes({"compose": {"include": [{"system": SNOMED}]}}) is None
    assert compose_codes({}) is None
    assert compose_codes({"compose": {"include": []}}) is None
    vs = {"compose": {"include": [{"system": SNOMED, "concept": [{"code": "1"}]}],
                      "exclude": [{"system": SNOMED, "concept": [{"code": "1"}]}]}}
    assert compose_codes(vs) is None


def test_compare_exact_near_intensional():
    vs = load("vs-alcohol.json")
    r3 = {(SNOMED, c) for c in ("783261004", "219006", "82581004")}
    m = compare(r3, vs)
    assert m == Match("near", [], [(SNOMED, "228276006")])
    assert compare(r3 | {(SNOMED, "228276006")}, vs).kind == "exact"
    assert compare(r3 | {(SNOMED, "5")}, vs).only_r3 == [(SNOMED, "5")]
    assert compare(r3, load("vs-intensional.json")).kind == "intensional"


def test_value_set_refs_normalises_legacy():
    assert value_set_refs(load("vs-refs.json")) == [
        "https://healthterminologies.gov.au/fhir/ValueSet/legacy-one",
        "http://example.org/ValueSet/plain",
        "https://healthterminologies.gov.au/fhir/ValueSet/legacy-two",
    ]


EXP = {"resourceType": "ValueSet", "expansion": {"contains": [
    {"system": SNOMED, "code": "1", "display": "One"},
    {"system": SNOMED, "code": "2", "contains": [{"system": SNOMED, "code": "3"}]}]}}


def test_expand_codes_nested_contains_and_request():
    from aucdi_tx.ncts import expand_codes
    seen = {}

    def post(url, body):
        seen["url"], seen["body"] = url, body
        return EXP
    vs = load("vs-intensional.json")
    assert expand_codes(vs, "http://x/fhir/", post) == {(SNOMED, c) for c in "123"}
    assert seen["url"] == "http://x/fhir/ValueSet/$expand"
    assert seen["body"]["parameter"] == [
        {"name": "valueSet", "resource": vs},
        {"name": "system-version",
         "valueUri": "http://snomed.info/sct|http://snomed.info/sct/32506021000036107"}]


def test_expand_codes_failure_is_none():
    from aucdi_tx.ncts import expand_codes

    def boom(url, body):
        raise OSError("down")
    assert expand_codes({}, "http://x", boom) is None
    assert expand_codes({}, "http://x", lambda u, b: {"resourceType": "OperationOutcome"}) is None


def test_compare_uses_expansion():
    vs = load("vs-intensional.json")
    r3 = {(SNOMED, c) for c in "123"}
    m = compare(r3, vs, expand=lambda v: set(r3))
    assert m.kind == "exact" and m.expanded
    assert compare(r3, vs, expand=lambda v: r3 | {(SNOMED, "9")}).only_ncts == [(SNOMED, "9")]
    assert compare(r3, vs, expand=lambda v: None).kind == "intensional"
    assert compare(r3, load("vs-alcohol.json"), expand=lambda v: 1 / 0).kind == "near"


def test_value_set_refs_skips_implicit_code_system_valuesets():
    vs = {"compose": {"include": [{"valueSet": [
        "http://snomed.info/sct/32506021000036107?fhir_vs=refset/1",
        "http://snomed.info/sct?fhir_vs",
        "https://healthterminologies.gov.au/fhir/ValueSet/x"]}]}}
    assert value_set_refs(vs) == ["https://healthterminologies.gov.au/fhir/ValueSet/x"]


def test_expand_codes_rejects_truncated_or_paged():
    from aucdi_tx.ncts import expand_codes, snomed_version
    one = [{"system": SNOMED, "code": "1"}]
    assert expand_codes({}, "b", lambda u, b: {"expansion": {"total": 5, "contains": one}}) is None
    assert expand_codes({}, "b", lambda u, b: {"expansion": {"offset": 10, "contains": one}}) is None
    assert expand_codes({}, "b", lambda u, b: {"expansion": {"total": 1, "contains": one}}) == {(SNOMED, "1")}
    assert snomed_version({"parameter": [{"name": "used-codesystem", "valueUri":
        "http://snomed.info/sct|http://snomed.info/sct/32506021000036107/version/20260430"}]}) == "20260430"


def test_find_refuses_paged_search_bundle():
    import pytest

    def f(url):
        return {"resourceType": "Bundle", "link": [{"relation": "next", "url": "x"}],
                "entry": [{"resource": {"resourceType": "ValueSet", "id": "a", "version": "1"}}]}
    with pytest.raises(SystemExit, match="next"):
        Ncts(BASE, fetch=f).find("http://x/ValueSet/a")
