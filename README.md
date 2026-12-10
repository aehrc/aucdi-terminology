# AUCDI Terminology IG

A SUSHI IG holding the terminology resources used by the AUCDI IG
([aehrc/aucdi-ig](https://github.com/aehrc/aucdi-ig)): AUCDI's own CodeSystems
and ValueSets, plus agreed NCTS resources that AUCDI references.

## Refreshing the content

Needs a local clone of aucdi-ig (default `../aucdi-ig`, set in
`pull-config.json`), SUSHI and Python 3.

```bash
scripts/pull_terminology.py discover          # report what would be pulled; writes nothing
scripts/pull_terminology.py pull              # write input/resources/ and input/pagecontent/sources.md
scripts/pull_terminology.py discover r2       # use another branch/ref of aucdi-ig
```

Every NCTS resource the script finds must be listed under `include` or
`exclude` in `pull-config.json`; `pull` refuses to run while any is
undecided. `pin` fixes a version (canonical -> version); otherwise the latest
active version is used. SNOMED CT and LOINC are excluded.

Everything in `input/resources/` and `input/pagecontent/sources.md` is
generated: don't edit it by hand.

## Building

```bash
./_build.sh
```
