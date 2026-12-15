from pathlib import Path

from aucdi_tx.data import Code, Element, by_resource, load, validate

ROOT = Path(__file__).resolve().parent.parent


def el(**kw):
    base = dict(group="G", element="E", section="1", page=1, kind="examples",
                text="t", resource="foo", codes=[Code("A", "1")])
    base.update(kw)
    return Element(**base)


def test_load_seed_file():
    source, elements = load(ROOT / "tests" / "fixtures" / "seed.yaml")
    assert "title" in source
    assert len(elements) == 2
    ncts, proposed = elements
    assert ncts.kind == "ncts"
    assert ncts.resource == "adverse-reaction-severity-1"
    assert proposed.codes[0] == Code("Active", "55561003")
    assert validate(elements) == []


def test_live_data_file_validates():
    _, elements = load(ROOT / "aucdi" / "r3-elements.yaml")
    assert validate(elements) == []


def test_kind_requirements():
    errs = validate([
        el(kind="ncts", resource=None, ncts=None, codes=[]),
        el(element="P", kind="proposed", resource=None, codes=[]),
        el(element="X", kind="examples", resource=None, codes=[]),
        el(element="N", kind="none", resource=None, codes=[], reason=None),
        el(element="U", kind="bogus"),
    ])
    joined = "\n".join(errs)
    assert "G · E" in joined and "ncts" in joined
    for name in ("G · P", "G · X", "G · N", "G · U"):
        assert name in joined
    assert "reason" in joined
    assert "bogus" in joined
    assert sum("G · P" in e for e in errs) >= 2  # resource and codes


def test_snomed_codes_are_digits():
    errs = validate([el(codes=[Code("X", "12a4")])])
    assert len(errs) == 1 and "G · E" in errs[0] and "12a4" in errs[0]


def test_shared_resource_codes_must_match():
    a = el(element="A", codes=[Code("X", "1")])
    b = el(element="B", codes=[Code("X", "2")])
    errs = validate([a, b])
    assert len(errs) == 1 and "G · A" in errs[0] and "G · B" in errs[0]
    assert validate([a, el(element="B", codes=[Code("X", "1")])]) == []


def test_resource_kind_conflict():
    created = el(element="A", resource="foo")
    ncts = el(element="B", kind="ncts", resource="foo", codes=[],
              ncts="https://x/ValueSet/foo")
    errs = validate([created, ncts])
    assert len(errs) == 1 and "foo" in errs[0]


def test_classification_codes_need_system():
    bad = el(classification={"system": "http://x", "source": "s"})
    assert len(validate([bad])) == 1
    good = el(classification={"system": "http://x", "source": "s"},
              codes=[Code("A", "1", system="http://x")])
    assert validate([good]) == []


def test_by_resource_groups_and_skips_none():
    a, b = el(element="A"), el(element="B")
    n = el(element="N", kind="none", resource=None, codes=[], reason="r")
    assert list(by_resource([a, n, b]).items()) == [("foo", [a, b])]


def test_interim_code_collision_is_an_error():
    e = el(codes=[Code("Partly able"), Code("Partly, able")])
    errs = validate([e])
    assert len(errs) == 1 and "foo-partly-able" in errs[0] and "G · E" in errs[0]
    assert validate([el(codes=[Code("Partly able"), Code("Fully able")])]) == []


def test_load_names_element_with_unknown_field(tmp_path):
    import pytest
    p = tmp_path / "d.yaml"
    p.write_text("elements:\n  - {group: G, element: E, section: '1', page: 1, kind: none,\n"
                 "     text: t, reason: r, bogus: 1}\n")
    with pytest.raises(SystemExit, match="G · E"):
        load(p)
