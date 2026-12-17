import json

import yaml
from urllib.parse import quote, unquote

import pytest

from aucdi_tx.data import SNOMED, Code, Element
from aucdi_tx.ncts import Ncts
from pull_terminology import main, plan, write

BASE = "http://ncts.test/fhir"
NC = "https://healthterminologies.gov.au/fhir/ValueSet/"
IG = {"version": "0.1.0", "publisher": "Australian e-Health Research Centre, CSIRO"}


def vs(rid, codes=None, refs=None, version="1.0.0"):
    inc = []
    if codes:
        inc.append({"system": SNOMED, "concept": [{"code": c} for c in codes]})
    if refs:
        inc.append({"valueSet": refs})
    return {"resourceType": "ValueSet", "id": rid, "url": NC + rid, "version": version,
            "status": "active", "meta": {"versionId": "1"}, "text": {"div": "x"},
            "compose": {"include": inc}}


def fetcher(store):
    def fetch(url):
        if "?url=" in url:
            path, q = url.split("?url=")
            kind = path.rsplit("/", 1)[1]
            canon = unquote(q)
            return {"resourceType": "Bundle", "entry": [
                {"resource": r} for r in store if r["url"] == canon
                and r["resourceType"] == kind]}
        rid = url.rsplit("/", 1)[1]
        return next(r for r in store if r["id"] == rid)
    return fetch


def ncts_for(store, pins=None):
    return Ncts(BASE, fetch=fetcher(store), pins=pins)


def severity():
    return Element(group="Adverse reaction", element="Severity", section="3.1.3", page=33,
                   kind="ncts", text="t", ncts=NC + "severity-1", resource="severity-1")


def status(ncts=None):
    return Element(group="Problem", element="Status", section="3.34.3", page=176,
                   kind="proposed", text="t", resource="problem-status", ncts=ncts,
                   codes=[Code("Active", "55561003"), Code("Inactive", "73425007")])


CONFIG = {"nctsBase": BASE, "include": {}, "exclude": {}, "sourceTitle": "R3"}


def test_plan_seed_outcomes():
    out = plan([severity(), status()], ncts_for([vs("severity-1", ["1"])]), CONFIG, IG, "2026-12-15")
    assert not out.errors and not out.undecided and not out.not_found
    cp = out.resources["ValueSet-severity-1"]
    assert cp["url"] == NC + "severity-1" and cp["version"] == "1.0.0"
    assert "meta" not in cp and "text" not in cp and cp["status"] == "active"
    cr = out.resources["ValueSet-problem-status"]
    assert cr["status"] == "draft"
    assert "ValueSet-severity-1" in out.intros and "ValueSet-problem-status" in out.intros
    assert "ValueSet-severity-1.html" in out.coverage


def test_plan_exact_candidate_becomes_copy():
    store = [vs("problem-status", ["55561003", "73425007"], version="2.0.0")]
    out = plan([status(NC + "problem-status")], ncts_for(store), CONFIG, IG, "2026-12-15")
    r = out.resources["ValueSet-problem-status"]
    assert r["status"] == "active" and r["version"] == "2.0.0"
    assert "Copied unchanged" in out.intros["ValueSet-problem-status"]


def test_plan_near_candidate_is_created_with_diff():
    store = [vs("cand", ["55561003", "999"])]
    out = plan([status(NC + "cand")], ncts_for(store), CONFIG, IG, "2026-12-15")
    r = out.resources["ValueSet-problem-status"]
    assert r["status"] == "draft"
    assert "73425007" in r["description"] and "999" in r["description"]
    assert "999" in out.intros["ValueSet-problem-status"]


def test_transitive_requires_decision():
    ref = NC + "child"
    store = [vs("severity-1", refs=[ref]), vs("child", ["5"])]
    out = plan([severity()], ncts_for(store), CONFIG, IG, "d")
    assert out.undecided == [ref]
    cfg = {**CONFIG, "include": {ref: "ok"}}
    out = plan([severity()], ncts_for(store), cfg, IG, "d")
    assert not out.undecided and "ValueSet-child" in out.resources
    assert "severity-1" in out.intros["ValueSet-child"]
    cfg = {**CONFIG, "exclude": {ref: "no"}}
    out = plan([severity()], ncts_for(store), cfg, IG, "d")
    assert not out.undecided and "ValueSet-child" not in out.resources


def test_not_found_and_id_mismatch_and_drift():
    out = plan([severity()], ncts_for([]), CONFIG, IG, "d")
    assert out.not_found == [NC + "severity-1"]
    store = [vs("other", ["1"])]
    store[0]["url"] = NC + "severity-1"
    out = plan([severity()], ncts_for(store), CONFIG, IG, "d")
    assert out.errors
    store = [vs("severity-1", ["1"], version="1.0.0"), vs("sev2", ["1"], version="2.0.0")]
    store[1]["url"] = NC + "severity-1"
    cfg = {**CONFIG, "pin": {NC + "severity-1": "1.0.0"}}
    out = plan([severity()], ncts_for(store, {NC + "severity-1": "1.0.0"}), cfg, IG, "d")
    assert any("2.0.0" in d for d in out.drift)


def test_drift_on_changed_outcome():
    first = plan([severity(), status()], ncts_for([vs("severity-1", ["1"])]), CONFIG, IG, "d")
    cfg = {**CONFIG, "previousCoverage": first.coverage}
    # the exact NCTS match has an id different from the data-file resource id
    store = [vs("severity-1", ["1"]), vs("ncts-status", ["55561003", "73425007"])]
    out = plan([severity(), status(NC + "ncts-status")], ncts_for(store), cfg, IG, "d")
    assert "ValueSet-ncts-status" in out.resources
    assert [d for d in out.drift if "Problem · Status" in d] == [
        "Problem · Status: outcome was 'Created (draft)', now 'NCTS copy (R3 values match exactly)'"]
    assert not any("Severity" in d for d in out.drift)


def test_drift_reads_old_coverage_format():
    old = ("| Data group | Element | R3 says | Resource | Outcome |\n| --- | --- | --- | --- | --- |\n"
           "| Adverse reaction | Severity | some \\| text | [severity-1](ValueSet-severity-1.html) | NCTS copy |\n")
    out = plan([severity()], ncts_for([vs("severity-1", ["1"])]), {**CONFIG, "previousCoverage": old}, IG, "d")
    assert out.drift == ["Adverse reaction · Severity: outcome was 'NCTS copy', now 'NCTS copy (named by R3)'"]


def make_root(tmp_path):
    (tmp_path / "aucdi").mkdir()
    (tmp_path / "aucdi" / "r3.yaml").write_text(
        "source: {title: R3}\nelements:\n"
        "  - {group: G, element: E, section: '1', page: 1, kind: ncts, text: t,\n"
        f"     ncts: {NC}severity-1}}\n")
    (tmp_path / "pull-config.json").write_text(json.dumps(
        {"nctsBase": BASE, "data": "aucdi/r3.yaml", "include": {}, "exclude": {}}))
    (tmp_path / "sushi-config.yaml").write_text(
        "version: 0.1.0\npublisher:\n  name: Australian e-Health Research Centre, CSIRO\n")
    for d in ("input/resources", "input/intro-notes", "input/pagecontent"):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / "input/resources/ValueSet-old.json").write_text("{}")
    (tmp_path / "input/intro-notes/ValueSet-old-intro.md").write_text("x")
    return tmp_path


def test_pull_refuses_unknown_ncts(tmp_path):
    root = make_root(tmp_path)
    assert main(["pull"], root=root, fetch=fetcher([])) == 1
    assert (root / "input/resources/ValueSet-old.json").exists()
    assert not (root / "input/pagecontent/coverage.md").exists()


def test_pull_removes_stale_outputs(tmp_path):
    root = make_root(tmp_path)
    assert main(["discover"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    assert (root / "input/resources/ValueSet-old.json").exists()
    assert main(["pull"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    assert not (root / "input/resources/ValueSet-old.json").exists()
    assert not (root / "input/intro-notes/ValueSet-old-intro.md").exists()
    assert (root / "input/resources/ValueSet-severity-1.json").exists()
    assert (root / "input/intro-notes/ValueSet-severity-1-intro.md").exists()
    assert (root / "input/pagecontent/coverage.md").exists()


def test_exact_copy_with_different_id_links_to_ncts_stem():
    store = [vs("ncts-status", ["55561003", "73425007"])]
    out = plan([status(NC + "ncts-status")], ncts_for(store), CONFIG, IG, "d")
    assert not out.errors
    assert "ValueSet-ncts-status" in out.resources and "ValueSet-problem-status" not in out.resources
    assert "(ValueSet-ncts-status.html)" in out.coverage
    assert "ValueSet-problem-status.html" not in out.coverage


def test_ncts_and_proposed_sharing_one_copy_merge():
    store = [vs("severity-1", ["55561003", "73425007"])]
    p = status(NC + "severity-1")
    out = plan([severity(), p], ncts_for(store), CONFIG, IG, "d")
    assert not out.errors and list(out.resources) == ["ValueSet-severity-1"]
    intro = out.intros["ValueSet-severity-1"]
    assert "Severity" in intro and "Status" in intro
    assert "Copied unchanged" in intro
    assert "names this NCTS ValueSet for: Adverse reaction · Severity." in intro
    assert "R3 lists its own values for: Problem · Status" in intro
    assert "| Problem | Status |" in out.coverage and "NCTS copy (named by R3)" in out.coverage
    assert "NCTS copy (R3 values match exactly)" in out.coverage
    out = plan([p, severity()], ncts_for(store), CONFIG, IG, "d")
    intro = out.intros["ValueSet-severity-1"]
    assert "names this NCTS ValueSet for: Adverse reaction · Severity." in intro
    assert "R3 lists its own values for: Problem · Status" in intro


def test_transitive_followed_from_draft_status_copy():
    ref = NC + "child"
    r = vs("severity-1", refs=[ref])
    r["status"] = "draft"
    out = plan([severity()], ncts_for([r]), CONFIG, IG, "d")
    assert out.undecided == [ref]


def test_plan_intensional_candidate_expanded_to_exact_copy():
    cand = vs("status-refset")
    cand["compose"] = {"include": [{"valueSet": ["http://snomed.info/sct?fhir_vs=refset/1"]}]}
    exp = {"expansion": {"parameter": [{"name": "used-codesystem", "valueUri":
        "http://snomed.info/sct|http://snomed.info/sct/32506021000036107/version/20260430"}],
        "contains": [{"system": SNOMED, "code": "55561003", "display": "Active"},
                                      {"system": SNOMED, "code": "73425007"}]}}
    calls = []

    def post(url, body):
        calls.append(url)
        return exp
    cfg = {**CONFIG, "expandBase": "http://onto.test/fhir"}
    out = plan([status(NC + "status-refset")], ncts_for([cand]), cfg, IG, "2026-12-15",
               expand_post=post)
    assert out.kinds["status-refset"] == "exact-copy"
    assert calls == ["http://onto.test/fhir/ValueSet/$expand"]
    assert "expanding the NCTS ValueSet on http://onto.test/fhir (SNOMED CT-AU 20260430)." in out.intros["ValueSet-status-refset"]
    # no expandBase -> as before
    out = plan([status(NC + "status-refset")], ncts_for([cand]), CONFIG, IG, "2026-12-15",
               expand_post=post)
    assert out.kinds["problem-status"] == "near"


def test_expansion_failure_is_warned():
    cand = vs("status-refset")
    cand["compose"] = {"include": [{"valueSet": ["http://snomed.info/sct?fhir_vs=refset/1"]}]}
    cfg = {**CONFIG, "expandBase": "http://onto.test/fhir"}

    def boom(url, body):
        raise OSError("down")
    out = plan([status(NC + "status-refset")], ncts_for([cand]), cfg, IG, "2026-12-15", expand_post=boom)
    assert out.kinds["problem-status"] == "near" and out.expansion_failed
    assert not out.undecided


def test_pull_refuses_on_expansion_failure_unless_allowed(tmp_path, capsys):
    root = make_root(tmp_path)
    (root / "aucdi" / "r3.yaml").write_text(
        "source: {title: R3}\nelements:\n"
        "  - {group: G, element: E, section: '1', page: 1, kind: proposed, text: t, resource: r,\n"
        f"     ncts: {NC}refset, codes: [{{code: '1', display: One}}]}}\n")
    cfg = json.loads((root / "pull-config.json").read_text())
    (root / "pull-config.json").write_text(json.dumps({**cfg, "expandBase": "http://onto.test/fhir"}))
    cand = vs("refset")
    cand["compose"] = {"include": [{"valueSet": ["http://snomed.info/sct?fhir_vs=refset/1"]}]}

    def boom(url, body):
        raise OSError("down")
    assert main(["pull"], root=root, fetch=fetcher([cand]), expand_post=boom) == 1
    assert "--allow-expansion-failures" in capsys.readouterr().out
    assert (root / "input/resources/ValueSet-old.json").exists()
    assert main(["pull", "--allow-expansion-failures"], root=root, fetch=fetcher([cand]),
                expand_post=boom) == 0
    assert (root / "input/fsh/ValueSet-r.fsh").exists()


def test_version_changes_additions_and_removals_reported(tmp_path, capsys):
    root = make_root(tmp_path)
    (root / "input/resources/ValueSet-old.json").write_text(json.dumps(
        {"resourceType": "ValueSet", "url": NC + "gone", "version": "3"}))
    (root / "input/resources/ValueSet-severity-1.json").write_text(json.dumps(
        {"resourceType": "ValueSet", "url": NC + "severity-1", "version": "0.9.0"}))
    assert main(["discover"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    text = capsys.readouterr().out
    assert f"{NC}severity-1: version 0.9.0 -> 1.0.0" in text
    assert f"{NC}gone: removed (was version 3)" in text
    (root / "input/resources/ValueSet-severity-1.json").unlink()
    assert main(["discover"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    assert f"{NC}severity-1: added (version 1.0.0)" in capsys.readouterr().out


def refset_case(version):
    cand = vs("sctau-reference-set-9", version="20261130")
    cand["compose"] = {"include": [{"valueSet": ["http://snomed.info/sct?fhir_vs=refset/9"]}]}
    exp = {"expansion": {"parameter": [{"name": "used-codesystem", "valueUri":
           f"http://snomed.info/sct|http://snomed.info/sct/32506021000036107/version/{version}"}],
           "contains": [{"system": SNOMED, "code": "55561003", "display": "Active"},
                        {"system": SNOMED, "code": "1", "display": "One"}]}}
    cfg = {**CONFIG, "expandBase": "http://onto.test/fhir"}
    return plan([status(NC + "sctau-reference-set-9")], ncts_for([cand]), cfg, IG, "d",
                expand_post=lambda url, body: exp)


def test_near_from_expansion_records_version_and_warns_on_mismatch():
    out = refset_case("20261130")
    assert out.kinds["problem-status"] == "near" and not out.warnings
    assert "(SNOMED CT-AU 20261130)" in out.intros["ValueSet-problem-status"]
    out = refset_case("20260430")
    assert len(out.warnings) == 1 and "20260430" in out.warnings[0] and "20261130" in out.warnings[0]
    assert not getattr(out, "expansion_failed", [])


def test_near_takes_ncts_displays_from_expansion_when_compose_has_none():
    store = [vs("cand", ["55561003", "999"])]
    exp = {"expansion": {"contains": [{"system": SNOMED, "code": "999", "display": "Nines"},
                                      {"system": SNOMED, "code": "55561003", "display": "Active"}]}}
    cfg = {**CONFIG, "expandBase": "http://onto.test/fhir"}
    out = plan([status(NC + "cand")], ncts_for(store), cfg, IG, "d", expand_post=lambda u, b: exp)
    intro = out.intros["ValueSet-problem-status"]
    assert "| SNOMED CT | 999 | Nines | no | yes |" in intro
    assert "Its codes were obtained by expanding" not in intro


def test_interim_codesystem_page_and_definitions():
    e = Element(group="Device", element="Type", section="3.2", page=9, kind="examples",
                text="R3 TEXT", resource="dev", notes=["element note"],
                codes=[Code("Stent", note="stent note"), Code("Hip", "123", note="SNOMED NOTE")])
    out = plan([e], ncts_for([]), CONFIG, IG, "d")
    page = out.intros["CodeSystem-aucdi-interim"]
    assert "### [Device Type](ValueSet-dev.html)" in page
    assert "SNOMED NOTE" not in page and "element note" not in page and "R3 TEXT" not in page
    cs = out.resources["CodeSystem-aucdi-interim"]
    assert cs["concept"] == [{"code": "dev-stent", "display": "Stent",
                              "definition": "R3 value for Device · Type"}]


def test_pull_writes_created_as_fsh_and_keeps_hand_written_fsh(tmp_path):
    root = make_root(tmp_path)
    (root / "input/fsh").mkdir(parents=True)
    (root / "input/fsh/hand.fsh").write_text("// hand written\n")
    (root / "input/fsh/ValueSet-stale.fsh").write_text(
        "// Generated by scripts/pull_terminology.py from aucdi/r3-elements.yaml. Do not edit:\n")
    assert main(["pull"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    assert (root / "input/fsh/hand.fsh").exists()
    assert not (root / "input/fsh/ValueSet-stale.fsh").exists()
    assert not list((root / "input/resources").glob("*.json")) or all(
        not json.loads(p.read_text())["url"].startswith("http://aucdi.au/")
        for p in (root / "input/resources").glob("*.json"))


def test_special_urls_block_added_replaced_and_removed():
    from pull_terminology import SPECIAL_BEGIN, set_special_urls
    base = "id: x\n\nparameters:\n  path-expansion-params: 'p.json'\n\nmenu:\n  Home: index.html\n"
    once = set_special_urls(base, ["https://b", "https://a"])
    assert "  special-url:\n    - https://a\n    - https://b\n" in once
    assert once.index("path-expansion-params") < once.index(SPECIAL_BEGIN) < once.index("menu:")
    assert yaml.safe_load(once)["parameters"]["special-url"] == ["https://a", "https://b"]
    twice = set_special_urls(once, ["https://c"])
    assert "https://a" not in twice and "    - https://c\n" in twice
    assert set_special_urls(twice, []) == base
    assert yaml.safe_load(set_special_urls("id: x\n", ["https://a"]))["parameters"] == {
        "special-url": ["https://a"]}


def test_pull_lists_ncts_copies_as_special_urls(tmp_path):
    root = make_root(tmp_path)
    assert main(["pull"], root=root, fetch=fetcher([vs("severity-1", ["1"])])) == 0
    cfg = yaml.safe_load((root / "sushi-config.yaml").read_text())
    assert cfg["parameters"]["special-url"] == [NC + "severity-1"]
