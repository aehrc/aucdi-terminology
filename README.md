# AUCDI Terminology IG

A SUSHI IG holding the terminology resources used by the AUCDI IG
([aehrc/aucdi-ig](https://github.com/aehrc/aucdi-ig)): AUCDI's own CodeSystems
and ValueSets, plus agreed NCTS resources that AUCDI references.

CI build: https://build.fhir.org/ig/aehrc/aucdi-terminology/ (rebuilt on every push to
`main`; build log at https://build.fhir.org/ig/aehrc/aucdi-terminology/branches/main/build.log).

## Refreshing the content

Needs `uv` (the script declares its dependencies). The input is the curated
R3 data file `aucdi/r3-elements.yaml` (path set in `pull-config.json`).

```bash
uv run scripts/pull_terminology.py discover   # report outcomes; calls NCTS, writes nothing
uv run scripts/pull_terminology.py pull       # write the generated files
```

Rules: NCTS ValueSets named by the data file are copied unchanged. Proposed or
example values that match an NCTS candidate exactly become a copy; otherwise
(including near matches) a draft ValueSet is created, with the differences
described. Values lacking a SNOMED CT code go in the draft `aucdi-interim`
CodeSystem. ValueSets referenced by copies must be listed under `include` or
`exclude` in `pull-config.json`; `pull` refuses to run while any is undecided,
not found, or the data file is invalid. It also refuses when an expansion on
`expandBase` fails (pass `--allow-expansion-failures` to write anyway). Drift
(outcome changes per element, version changes, added and removed resources)
is reported but does not block. `pin` fixes an NCTS version
(canonical -> version); otherwise the latest active version is used.

Generated, do not edit by hand: `input/resources/`, `input/intro-notes/*-intro.md`
and `input/pagecontent/coverage.md`.

Tests: `uv run --with pytest --with pyyaml pytest`

## Building

```bash
./_build.sh
```
