import json
import shutil
import subprocess

import pytest

from aucdi_tx import fsh
from aucdi_tx.build import CANONICAL, build_interim, build_valueset
from aucdi_tx.data import Code, Element

IG = {"version": "0.1.0", "publisher": 'Test "Publisher"'}


def el(codes, **kw):
    base = dict(group="Problem/Diagnosis", element="Status", section="4.1", page=12,
                kind="proposed", text="t", resource="problem-diagnosis-status", codes=codes)
    base.update(kw)
    return Element(**base)


def resources():
    vs = build_valueset("problem-diagnosis-status", [el([
        Code("Active", "55561003", note='Say "active" \\ not live'),
        Code("Partially able (with help)", None),
        Code("Level 1", "1 10", system="https://example.org/cs")])], IG)
    cs = build_interim([("problem-diagnosis-status", "Partially able (with help)", "R3 value")], IG)
    return vs, cs


def test_strings_and_codes_are_escaped():
    assert fsh.string('a "b" \\c') == '"a \\"b\\" \\\\c"'
    assert fsh.code("55561003") == "#55561003"
    assert fsh.code("has space") == '#"has space"'


def test_valueset_fsh():
    vs, _ = resources()
    text = fsh.to_fsh(vs)
    assert text.startswith(fsh.HEADER)
    assert "ValueSet: ProblemDiagnosisStatus\nId: problem-diagnosis-status\n" in text
    assert 'Description: """\nDraft ValueSet' in text
    assert "* ^status = #draft" in text and "* ^url" not in text
    assert ('* $sct|http://snomed.info/sct/32506021000036107#55561003 "Active"') in text
    assert '* $interim#problem-diagnosis-status-partially-able-with-help "Partially able (with help)"' in text


def test_codesystem_fsh():
    _, cs = resources()
    text = fsh.to_fsh(cs)
    assert "CodeSystem: AucdiInterim\nId: aucdi-interim\n" in text
    assert "* ^content = #complete" in text and "* ^caseSensitive = true" in text
    assert '* #problem-diagnosis-status-partially-able-with-help "Partially able (with help)" "R3 value"' in text


def test_only_created_resources_are_fsh():
    vs, cs = resources()
    assert fsh.is_created(vs) and fsh.is_created(cs)
    assert not fsh.is_created({"url": "https://healthterminologies.gov.au/fhir/ValueSet/x"})
    assert not fsh.is_created({"url": CANONICAL + "-other/ValueSet/x"})


def test_read_versions_only_generated(tmp_path):
    vs, cs = resources()
    (tmp_path / "ValueSet-a.fsh").write_text(fsh.to_fsh(vs))
    (tmp_path / "CodeSystem-b.fsh").write_text(fsh.to_fsh(cs))
    (tmp_path / "hand.fsh").write_text('ValueSet: Hand\nId: hand\n* ^version = "9"\n')
    assert fsh.read_versions(tmp_path) == {vs["url"]: "0.1.0", cs["url"]: "0.1.0"}


def test_unrepresentable_description_refused():
    with pytest.raises(ValueError):
        fsh.long_string('line one\n  indented """ line')


@pytest.mark.skipif(shutil.which("sushi") is None, reason="SUSHI not installed")
def test_sushi_round_trip(tmp_path):
    """SUSHI must turn the FSH back into exactly the resources build.py produced."""
    vs, cs = resources()
    (tmp_path / "sushi-config.yaml").write_text(
        f"id: t\ncanonical: {CANONICAL}\nname: T\nstatus: draft\nversion: 0.1.0\n"
        "fhirVersion: 4.0.1\nFSHOnly: true\n")
    d = tmp_path / "input" / "fsh"
    d.mkdir(parents=True)
    (d / "aliases.fsh").write_text(fsh.ALIASES)
    for r in (vs, cs):
        (d / f"{r['resourceType']}-{r['id']}.fsh").write_text(fsh.to_fsh(r))
    subprocess.run(["sushi", "build", str(tmp_path)], check=True, capture_output=True)
    out = tmp_path / "fsh-generated" / "resources"
    assert json.loads((out / f"ValueSet-{vs['id']}.json").read_text()) == vs
    got = json.loads((out / "CodeSystem-aucdi-interim.json").read_text())
    assert got.pop("count") == len(cs["concept"])  # SUSHI adds count
    assert got == cs
