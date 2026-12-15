# AUCDI R3 Terminology Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fill the AUCDI Terminology IG with every ValueSet (and the interim CodeSystem) AUCDI Release 3 calls for: NCTS copies where NCTS matches, draft created resources otherwise, each with a provenance page quoting R3.

**Architecture:** A hand-curated YAML file (`aucdi/r3-elements.yaml`, one entry per R3 element) is the single source. `scripts/pull_terminology.py` loads it, fetches and compares NCTS resources, builds the created resources, and writes `input/resources/*.json`, `input/intro-notes/*-intro.md` and `input/pagecontent/coverage.md`. Logic lives in small modules under `scripts/aucdi_tx/`, unit-tested without network.

**Tech Stack:** Python ≥3.11 via `uv` (PEP 723 header; system Python is 3.9), PyYAML, pytest, NCTS FHIR R4 API, SUSHI 3.19 / IG Publisher, Ontoserver MCP (`lookup_concept`) for curation.

**Spec:** `docs/superpowers/specs/2026-12-15-aucdi-r3-terminology-design.md`

## Global Constraints

- IG: id `au.cdi.terminology`, canonical `http://aucdi.au/fhir/terminology`, FHIR 4.0.1.
- Created resource urls: `http://aucdi.au/fhir/terminology/ValueSet/<id>`; interim CodeSystem `http://aucdi.au/fhir/terminology/CodeSystem/aucdi-interim`.
- Every created resource: `status = draft`, `experimental = false`, version = IG version from `sushi-config.yaml`, publisher from `sushi-config.yaml`.
- SNOMED in created composes: system `http://snomed.info/sct`, version `http://snomed.info/sct/32506021000036107`.
- NCTS base `https://api.healthterminologies.gov.au/integration/R4/fhir`; no `$expand` on the public API. NCTS copies keep their url, id, version and status; only `meta` is stripped.
- Never pull SNOMED CT or LOINC CodeSystems.
- R3 codes and displays are used exactly as R3 prints them; inactive codes and display differences get a note naming the replacement / preferred term.
- Values from a named non-SNOMED classification use its real codes; the note says no FHIR CodeSystem backs the system.
- Codes R3 prints that are not concepts become interim codes; the note quotes what R3 printed.
- Two elements share a resource only if they name the same NCTS ValueSet or list identical values.
- Run everything with `uv`: tests `uv run --with pytest --with pyyaml pytest`, script `scripts/pull_terminology.py` (shebang `#!/usr/bin/env -S uv run --script`).
- Commit to `main` in aehrc/aucdi-terminology; end commit messages with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. An NCTS canonical in the data file that NCTS doesn't know (typo, guessed id) → `discover` lists it as NOT FOUND and `pull` exits non-zero without writing. (Task 5 test `test_pull_refuses_unknown_ncts`.)
2. Two elements naming the same created resource with different code lists → validation error naming both elements. (Task 1 test `test_shared_resource_codes_must_match`.)
3. NCTS has several versions of a ValueSet, some retired or draft → latest active is taken; a `pin` wins. (Task 2 test `test_find_prefers_latest_active_and_pin`.)
4. Displays or R3 text containing `|`, `*`, `<` or line breaks → page tables and quotes still render (pipes escaped in table cells, text quoted line by line). (Task 4 test `test_markdown_escaping`.)
5. A resource dropped from the data file → its JSON and intro note are removed on the next `pull` (generated files are wiped and rewritten, nothing stale left). (Task 5 test `test_pull_removes_stale_outputs`.)

---

### Task 1: Data file schema, loader and validator

**Files:**
- Create: `scripts/aucdi_tx/__init__.py` (empty), `scripts/aucdi_tx/data.py`
- Create: `aucdi/source/AUCDI-Release-3_For-Publication_June-2026_V1.0.txt` (from `pdftotext -layout ~/Downloads/AUCDI-Release-3_For-Publication_June-2026_V1.0-2.pdf <that path>`)
- Create: `aucdi/r3-elements.yaml` with the header and two seed entries (Adverse reaction · Severity as `ncts`; Problem/Diagnosis · Status as `proposed` with 55561003 Active, 73425007 Inactive)
- Test: `tests/test_data.py`, `tests/conftest.py` (adds `scripts/` to `sys.path`)

**Interfaces:**
- Produces:
  - `SNOMED = "http://snomed.info/sct"`
  - `@dataclass(frozen=True) Code(display: str, code: str | None = None, system: str = SNOMED, note: str | None = None)`; `code is None` ⇒ interim value.
  - `@dataclass Element(group, element, section: str, page: int, kind: str, text: str, resource: str | None = None, ncts: str | None = None, codes: list[Code] = [], notes: list[str] = [], classification: dict | None = None, reason: str | None = None)`; `classification = {"system": str, "source": str}`; `kind ∈ {"ncts","proposed","examples","none"}`.
  - `load(path: Path) -> tuple[dict, list[Element]]` — returns the file's `source` header and elements.
  - `validate(elements: list[Element]) -> list[str]` — error strings, empty when valid.
  - `by_resource(elements) -> dict[str, list[Element]]` — insertion-ordered, skips `kind == "none"`.

YAML entry shape (the schema; seed entries follow it):

```yaml
source:
  title: AUCDI Release 3, For Publication, June 2026, V1.0
  file: aucdi/source/AUCDI-Release-3_For-Publication_June-2026_V1.0.txt
elements:
  - group: Problem/Diagnosis
    element: Status
    section: "4.2.1"
    page: 41
    kind: proposed
    resource: problem-diagnosis-status
    ncts: null            # candidate canonical, optional for proposed/examples
    codes:
      - {code: "55561003", display: Active}
      - {code: "73425007", display: Inactive}
    text: |
      <verbatim R3 rows for the element>
```

- [ ] **Step 1: Write failing tests** in `tests/test_data.py`:
  - `test_load_seed_file`: `load(Path("aucdi/r3-elements.yaml"))` returns 2 elements; the proposed one has `codes[0] == Code("Active", "55561003")`.
  - `test_kind_requirements`: `validate` reports an error for `ncts` without `ncts`, `proposed`/`examples` without `resource` or without `codes`, `none` without `reason`, unknown `kind`.
  - `test_snomed_codes_are_digits`: a `Code("X", "12a4")` with SNOMED system → error mentioning the element and `12a4`.
  - `test_shared_resource_codes_must_match`: two `examples` elements with `resource: foo` and different codes → one error naming both `group · element`; identical codes → no error.
  - `test_resource_kind_conflict`: an `ncts` element whose `resource` equals a created element's `resource` → error.
  - `test_classification_codes_need_system`: element with `classification` whose codes keep the default SNOMED system → error.
- [ ] **Step 2: Run** `uv run --with pytest --with pyyaml pytest tests/test_data.py -v` → FAIL (module missing).
- [ ] **Step 3: Implement `data.py`**, convert the PDF to the source text, write the seed YAML. For `ncts` elements `resource` defaults to the last path segment of `ncts`.
- [ ] **Step 4: Run the tests** → PASS.
- [ ] **Step 5: Commit** `feat: R3 element data file schema and validator`.

### Task 2: NCTS client and comparison

**Files:**
- Create: `scripts/aucdi_tx/ncts.py`
- Test: `tests/test_ncts.py`, fixtures `tests/fixtures/ncts/*.json` (small hand-written Bundles/ValueSets)

**Interfaces:**
- Consumes: `data.SNOMED`.
- Produces:
  - `class Ncts(base: str, fetch: Callable[[str], dict] = http_get_json, pins: dict[str, str] = {})`
    - `find(canonical: str, kind: str = "ValueSet") -> tuple[dict, list[str]] | None` — search `?url=`, latest active by version (else latest any), or the pinned version (SystemExit if pin absent); full read by id; returns `(resource_without_meta, all_versions_sorted)`. Results cached per canonical.
  - `compose_codes(vs: dict) -> set[tuple[str, str]] | None` — `(system, code)` across `compose.include[].concept`; `None` if any include/exclude has `filter` or `valueSet`, or there is any exclude.
  - `@dataclass Match(kind: str, only_r3: list[tuple[str,str]], only_ncts: list[tuple[str,str]])`, `kind ∈ {"exact","near","intensional"}`.
  - `compare(r3: set[tuple[str,str]], vs: dict) -> Match`.
  - `value_set_refs(vs: dict) -> list[str]` — compose include/exclude `valueSet` canonicals, versions stripped, legacy `.../integration/R4/fhir/ValueSet/x` URLs normalised to `https://healthterminologies.gov.au/fhir/ValueSet/x` (reuse `normalise` from the current script).

- [ ] **Step 1: Write failing tests:** `test_find_prefers_latest_active_and_pin` (versions 1.0.0 active, 2.0.0 retired, 1.1.0 active → 1.1.0; pin 1.0.0 → 1.0.0; meta stripped), `test_find_missing_returns_none`, `test_compose_codes_enumerated_and_intensional`, `test_compare_exact_near_intensional` (alcohol example: R3 {783261004, 219006, 82581004} vs NCTS those + 228276006 → near, `only_ncts == [(SNOMED, "228276006")]`), `test_value_set_refs_normalises_legacy`. Use a fake `fetch` that maps URLs to fixture files.
- [ ] **Step 2: Run** `uv run --with pytest --with pyyaml pytest tests/test_ncts.py -v` → FAIL.
- [ ] **Step 3: Implement `ncts.py`** (`http_get_json` = urllib with `Accept: application/fhir+json`, 120 s timeout).
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `feat: NCTS client and R3 comparison`.

### Task 3: Created resources

**Files:**
- Create: `scripts/aucdi_tx/build.py`
- Test: `tests/test_build.py`

**Interfaces:**
- Consumes: `data.Code`, `data.Element`, `ncts.Match`.
- Produces:
  - constants `CANONICAL = "http://aucdi.au/fhir/terminology"`, `INTERIM_URL = CANONICAL + "/CodeSystem/aucdi-interim"`, `SCT_AU = "http://snomed.info/sct/32506021000036107"`.
  - `interim_code(resource_id: str, display: str) -> str` — `f"{resource_id}-{slug}"`, slug = lowercase, non-alphanumerics → `-`, collapsed and trimmed.
  - `build_valueset(resource_id: str, elements: list[Element], ig: dict, match: Match | None = None, ncts_ref: str | None = None) -> dict` — `ig = {"version", "publisher"}`; `name` = PascalCase of id; `title` = first element's `group` + " " + `element`; `description` = `describe(...)`; compose: one include per system in first-seen order — SNOMED include carries `version: SCT_AU`, interim values go under `INTERIM_URL` with `interim_code`, classification codes under their own system with no version; each concept keeps R3's display.
  - `describe(elements, match, ncts_ref) -> str` — markdown: "Draft ValueSet created for AUCDI Release 3 … for terminologist review." + "Used by: …" + every code `note` and element `notes` as bullets + for near: "Nearly matches NCTS `<ncts_ref>`: only in R3: …; only in NCTS: …" + for classification: "No FHIR CodeSystem backs `<system>`; codes taken from <source>."
  - `build_interim(values: list[tuple[str, str]], ig: dict) -> dict` — `values = [(resource_id, display)]`, deduped; CodeSystem id `aucdi-interim`, `status draft`, `content complete`, `caseSensitive true`, concepts sorted by code.

- [ ] **Step 1: Write failing tests:** `test_interim_code_slug` (`("functional-ability", "Partially able (with help)")` → `"functional-ability-partially-able-with-help"`), `test_build_valueset_snomed` (problem-diagnosis-status: url, `status == "draft"`, version `0.1.0`, include version `SCT_AU`, displays as R3), `test_build_valueset_mixed_systems` (SNOMED + interim + classification in that order), `test_describe_notes_and_near` (inactive note text present verbatim; near lists both sides), `test_build_interim_dedup_sorted`.
- [ ] **Step 2: Run** `uv run --with pytest --with pyyaml pytest tests/test_build.py -v` → FAIL.
- [ ] **Step 3: Implement `build.py`.**
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `feat: build draft ValueSets and interim CodeSystem`.

### Task 4: Pages

**Files:**
- Create: `scripts/aucdi_tx/pages.py`
- Test: `tests/test_pages.py`

**Interfaces:**
- Consumes: `data.Element`, `ncts.Match`.
- Produces:
  - `@dataclass Provenance(kind: str, ncts_url: str | None = None, ncts_version: str | None = None, match: Match | None = None, fetched: str | None = None, referenced_by: list[str] = [])`; `kind ∈ {"ncts-copy","exact-copy","created","near","transitive","interim"}`.
  - `intro_page(resource: dict, elements: list[Element], prov: Provenance) -> str` — sections "Provenance" (one sentence per kind, e.g. "Copied unchanged from NCTS `url|version` on 2026-12-15."; exact-copy adds "R3 proposed these values, which match the NCTS ValueSet exactly."; near adds a table *Code · Display · In R3 · In NCTS*; created says "Created for AUCDI Release 3 (draft, for terminologist review)."; transitive names the referencing resources), "Notes" (code/element notes, if any), "Used by AUCDI Release 3" (bullet per element: `group · element` (section, page)), "R3 text" (per element, its `text` as a blockquote).
  - `coverage_page(elements, outcome_by_resource: dict[str, str], run: dict) -> str` — table *Data group · Element · R3 says · Resource · Outcome* for every element (links `ValueSet-<id>.html`; `none` rows show `reason`), then run details (`run = {"date", "nctsBase", "source_title"}`).
  - `md_cell(s: str) -> str` (escape `|`, newlines → `<br/>`), `md_quote(s: str) -> str`.

- [ ] **Step 1: Write failing tests:** `test_intro_ncts_copy`, `test_intro_near_table`, `test_intro_quotes_r3_text`, `test_coverage_lists_none_elements`, `test_markdown_escaping` (display `"A | B"` and text with `<` and blank lines render intact).
- [ ] **Step 2: Run** `uv run --with pytest --with pyyaml pytest tests/test_pages.py -v` → FAIL.
- [ ] **Step 3: Implement `pages.py`.**
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `feat: provenance and coverage pages`.

### Task 5: Pipeline and CLI

**Files:**
- Rewrite: `scripts/pull_terminology.py` (PEP 723 header: `requires-python = ">=3.11"`, `dependencies = ["pyyaml"]`)
- Modify: `pull-config.json` (drop `aucdiRepo`, `aucdiRef` and the three ValueSet excludes; keep SNOMED/LOINC excludes, `include`, `pin`; add `"data": "aucdi/r3-elements.yaml"`)
- Modify: `sushi-config.yaml` (pages `index.md`, `coverage.md` "R3 coverage"; menu Home, R3 coverage, Artifacts)
- Delete: `input/pagecontent/sources.md`, the 6 `input/resources/*aucdi-*.json`
- Modify: `README.md`, `input/pagecontent/index.md` (describe the new source and the draft/copy rules)
- Test: `tests/test_pipeline.py`

**Interfaces:**
- Consumes: everything above.
- Produces:
  - `@dataclass Outcome(resources: dict[str, dict], intros: dict[str, str], coverage: str, undecided: list[str], not_found: list[str], drift: list[str], errors: list[str])` — keys of `resources`/`intros` are file stems `ValueSet-<id>` / `CodeSystem-<id>`.
  - `plan(elements: list[Element], ncts: Ncts, config: dict, ig: dict, today: str) -> Outcome` — per resource: `ncts` kind → `find`, copy (`ncts-copy`); created kinds with `ncts` candidate → `compare`: exact → copy (`exact-copy`), near/intensional → created (`near`); else `created`. Follow `value_set_refs` of every copy transitively: in `config["include"]` → copy (`transitive`), in `exclude` → skip, otherwise → `undecided`. Interim CodeSystem built if any interim value exists. `drift` reports exact matches that a data-file comment marks near (none expected initially) and copies whose NCTS has versions newer than a pin.
  - `write(outcome, root: Path)` — wipes `input/resources/*.json` and `input/intro-notes/*-intro.md`, writes the new ones and `input/pagecontent/coverage.md`.
  - `main(argv) -> int` — `discover` prints a report (counts by outcome, undecided, not found, drift, errors) and writes nothing; `pull` additionally writes, but returns 1 without writing if `errors`, `undecided` or `not_found` is non-empty. Validation errors from `data.validate` go into `errors`.

- [ ] **Step 1: Write failing tests** using a fake `Ncts` fetch and a tmp root: `test_plan_seed_outcomes` (severity → `ncts-copy`; problem status → `created`, draft), `test_plan_exact_candidate_becomes_copy`, `test_plan_near_candidate_is_created_with_diff`, `test_transitive_requires_decision`, `test_pull_refuses_unknown_ncts` (exit 1, root untouched), `test_pull_removes_stale_outputs` (pre-existing `ValueSet-old.json` and `ValueSet-old-intro.md` gone after write).
- [ ] **Step 2: Run** `uv run --with pytest --with pyyaml pytest tests/test_pipeline.py -v` → FAIL.
- [ ] **Step 3: Implement** the script, config, sushi-config, page and README changes; delete the old resources and `sources.md`.
- [ ] **Step 4: Run** the whole suite `uv run --with pytest --with pyyaml pytest -v` → PASS; then `scripts/pull_terminology.py pull` on the seed data → writes 2 ValueSets + intros + coverage; `sushi build .` → 0 errors.
- [ ] **Step 5: Commit** `feat: generate IG terminology from R3 data file`.

### Tasks 6–8: Curate the R3 elements

One task per range of the committed R3 text (`aucdi/source/...txt`), so each can be reviewed alone. Ranges by the "Code system/value" row line numbers in the text as converted (re-find with `grep -n "Code system/value"` and use the same split points if lines shift):

- **Task 6:** sections up to and including the block at ~line 3771 (adverse reaction through problem/diagnosis; ~22 elements). Includes the two seed entries — replace them with the curated versions.
- **Task 7:** blocks from ~line 4154 to ~line 6451 (~26 elements: procedures, devices, diagnostic imaging requests, medications).
- **Task 8:** blocks from ~line 6805 to the end (~26 elements: pathology requests, vital signs, sex/gender, substance use, alcohol, tobacco/vaping, immunisation, etc.).

Skip the legend table at ~line 979.

**Files:** Modify `aucdi/r3-elements.yaml` (append entries in R3 order).

**Interfaces:** Consumes the schema of Task 1. No code changes.

Per element (each of the steps below covers all elements in the task's range):

- [ ] **Step 1: Write the entry**: `group`, `element`, `section`, `page` (PDF page printed in the footer), `kind` from the "Code system/value set" row (`ncts` if "The X value set published by the NCTS is recommended"; `proposed` if "the following … value set is proposed"; `examples` if "Example values are provided for guidance only"; `none` if no national terminology), `text` = the element's definition, Code system/value set, Examples and Considerations rows verbatim (re-flowed from the layout columns, wording unchanged).
- [ ] **Step 2: Resolve NCTS for `ncts` elements**: find the canonical by title on `GET {nctsBase}/ValueSet?title:contains=<words>&_elements=url,title,version,status`; set `ncts` to the canonical whose title matches R3's name. Elements naming the same NCTS ValueSet get the same canonical.
- [ ] **Step 3: Codes for `proposed`/`examples`**: copy each value as printed. SNOMED: `code` + `display` as R3 prints; look each up with Ontoserver `lookup_concept` (system `http://snomed.info/sct`, version `http://snomed.info/sct/32506021000036107`). If inactive, add `note: "R3 code <c> is inactive in SNOMED CT-AU; replacement <c2> |<display>|."` (replacement from the lookup's historical association; "no replacement given" if none). If the display differs from the AU preferred term, `note: "SNOMED CT-AU preferred term: <term>."`. Not a concept at all → no `code`, and an element `notes` entry quoting what R3 printed. Text only → `{display}` only, unless R3 names a classification (e.g. ASCED): then set `classification: {system, source}` (system URI from THO/NCTS if one exists, else the publisher's URI with an element note saying it was chosen) and real codes from the publisher's listing, cited in `source`.
- [ ] **Step 4: NCTS candidate** for `proposed`/`examples`: title-search NCTS for the concept; set `ncts` when a ValueSet covers the same idea (e.g. Alcohol consumption · Overall status → `https://healthterminologies.gov.au/fhir/ValueSet/alcohol-intake-status-1`). The script decides exact vs near.
- [ ] **Step 5: `resource` ids**: kebab-case `<group>-<element>` shortened sensibly (e.g. `problem-diagnosis-status`); reuse an id only when the code list is identical (validator enforces).
- [ ] **Step 6: Verify**: `scripts/pull_terminology.py discover` → no errors, no NOT FOUND; reconcile the counts with the R3 blocks in the range (one entry per block).
- [ ] **Step 7: Commit** `data: curate R3 elements <range>`.

Task 6 checks from an earlier review (must hold): Adverse reaction · Severity → `ncts` adverse-reaction-severity-1; Problem/Diagnosis · Status → 55561003, 73425007. Task 7: Implanted device status → 397578001, 1371712001; device name → `none` (GMDN mentioned). Task 8: blood pressure body position has 7 codes incl. 933652241000036101 and 414585002; functional ability includes 933652251000036103; Service request urgency → `ncts` service-request-urgency-1; Pathology fasting status → `ncts` pathology-fasting-status-1; Alcohol overall status has NCTS candidate alcohol-intake-status-1 (outcome near); Substance use overall status → interim codes with an R3-error note; LMP certainty → interim Certain/Uncertain; pulse regularity 4 codes; vaping status 3 codes.

### Task 9: Full pull and verification

**Files:** generated `input/resources/`, `input/intro-notes/`, `input/pagecontent/coverage.md`; possibly `pull-config.json` (`include`/`exclude` for transitive NCTS refs — **ask the user** for each undecided one, do not decide yourself).

- [ ] **Step 1:** `scripts/pull_terminology.py discover` → report. List undecided transitive NCTS references for the user; record their decisions in `pull-config.json`.
- [ ] **Step 2:** `scripts/pull_terminology.py pull` → exit 0; counts: one coverage row per R3 element (74), resources = distinct NCTS copies + created + interim.
- [ ] **Step 3:** `sushi build .` → 0 errors. Run the IG Publisher (`java -jar input-cache/publisher.jar -ig .`) and confirm it gets past loading and validation (it fails later at Jekyll on this machine — known environment issue); note qa errors about the generated resources and fix those caused by the generator.
- [ ] **Step 4:** Spot-check five intro pages (one per provenance kind present) against the R3 text.
- [ ] **Step 5:** Commit `build: AUCDI R3 terminology` and push to `origin main`.
