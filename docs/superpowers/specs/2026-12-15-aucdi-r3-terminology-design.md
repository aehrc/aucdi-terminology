# AUCDI R3 terminology in the AUCDI Terminology IG — design

Date: 2026-12-15. Repo: aehrc/aucdi-terminology (private).

## Intent

The AUCDI Terminology IG (`au.cdi.terminology`, canonical
`http://aucdi.au/fhir/terminology`) becomes the home of every ValueSet (and any
CodeSystem) that AUCDI Release 3 calls for, so terminologists can review them in
one place. AUCDI R3 is a PDF ("AUCDI Release 3, For Publication, June 2026,
V1.0"); it describes terminology per data element in prose, not as FHIR.

An earlier prototype worked from AUCDI R2 and the R3 draft, and most of its 13 ValueSets disagree with R3 final. This IG takes an approach in which
every resource traces back to an R3 element.

## Goals

- One resource per distinct terminology need in R3 (74 elements with a
  "Code system/value set" row, excluding the table legend near the start;
  category counts below are approximate until curation).
- NCTS resource matches R3 exactly → include a copy of the NCTS resource.
- NCTS resource nearly matches → create our own resource and document the
  discrepancy against the NCTS one.
- No NCTS resource → create our own.
- Every created resource has `status = draft` (for terminologist review).
- Every resource's page in the IG carries a short provenance summary and the R3
  descriptive text for the element(s) it serves, where R3 has any.

## Non-goals

- Pulling SNOMED CT or LOINC CodeSystems (user decision).
- The 6 AUCDI metadata resources (collections, releases, use cases) currently in
  the IG: removed; they belong in the AUCDI logical model IG.
- Building from aehrc/aucdi-ig: it carries only 2 data groups. The aucdi-ig
  build step is dropped from the script.
- Logical models or bindings: this IG holds terminology only.

## Anti-goals

- A resource whose content is not traceable to R3 text (a problem with the earlier prototype).
- Created resources presented as agreed national content: they are draft and say
  so.

## The R3 element categories

| R3 says | Count | Result |
| --- | --- | --- |
| "The X value set published by the NCTS is recommended" | ~37 (≈23 distinct) | Copy of the NCTS ValueSet |
| "No published NCTS value set … the following is proposed" | ~17 | Created ValueSet, unless an NCTS ValueSet matches exactly (copy) or nearly (created + discrepancy) |
| "No published NCTS value set. Example values … for guidance only" | ~22 | Created draft ValueSet from the examples (user decision: make them; they can be removed later) |
| "No agreed national terminology" (device name, GMDN mentioned) | 2 | No resource; listed on the coverage page |

Example values listed under an NCTS-recommended element are not turned into
resources; they appear in that element's R3 text on the page.

## Approach (chosen: data file + generator)

Considered:
1. **Curated data file + generator in this repo (chosen).** One hand-checked
   entry per R3 element; the script builds resources and pages from it and
   re-checks NCTS each run, so drift (a near match becoming exact, a new NCTS
   version) is reported. Most setup up front; reusable for R4.
2. Hand-written FSH per resource. Faster start; provenance, NCTS comparisons and
   copies maintained by hand, NCTS drift unnoticed.
3. Adapt the earlier prototype. Most of its ValueSets don't match R3 final, its source data is not in a repository, and it has no NCTS copy step.

## Design

### Data file: `aucdi/r3-elements.yaml`

Hand-curated from the R3 PDF text, one entry per R3 element with terminology
guidance. Fields:

- `group`, `element`: R3 data group and data element names as printed.
- `section`, `page`: R3 section number and PDF page, for citation.
- `text`: R3 descriptive text for the element (definition row, and the "Code
  system/value set", "Examples" and "Considerations" rows), verbatim.
- `kind`: `ncts` | `proposed` | `examples` | `none`.
- `ncts`: for `ncts`, the NCTS canonical R3 names. For `proposed`/`examples`,
  an optional NCTS candidate canonical found by searching NCTS.
- `codes`: for `proposed`/`examples`, the values R3 lists, each `{code,
  display}` (SNOMED CT-AU) or `{display}` only (text-only value → interim code).
- `resource`: id of the resource this element maps to. Elements share a
  resource only when they name the same NCTS ValueSet or list exactly the same
  values (builder's call, for traceability); overlapping but different lists
  get one resource each.

The R3 PDF is converted with `pdftotext -layout` and the conversion output is
committed under `aucdi/source/` with the PDF's name and date, so entries can be
re-checked without the scratch copy.

### Script: `scripts/pull_terminology.py` (rewritten)

Runs under `uv run --script` (PEP 723 header, Python ≥3.11, PyYAML); system
Python is 3.9 without PyYAML.

1. Load the data file; validate (every entry has a kind, codes where required,
   SNOMED codes are digits, no resource id claimed by entries of different
   kinds).
2. **NCTS copies.** For each distinct `ncts` canonical: search NCTS by url,
   take the latest active version (or a `pin` in `pull-config.json`), read it
   by id, strip `meta`, write it unchanged. Follow its compose `valueSet`
   references transitively; those need an `include` entry in
   `pull-config.json` (existing undecided gate kept). SNOMED/LOINC CodeSystems
   stay excluded.
3. **Candidates.** For `proposed`/`examples` entries with an NCTS candidate:
   fetch it; if its compose is an enumeration, compare code sets (the public
   NCTS API has no `$expand`): equal → **exact**, copy it; otherwise
   **near**, create ours and record codes only in R3 / only in NCTS. An
   intensional NCTS candidate (filters/ECL) cannot be compared automatically:
   treated as near, with the NCTS definition shown for manual review.
4. **Created ValueSets.** id = `resource`, url
   `http://aucdi.au/fhir/terminology/ValueSet/<id>`, `status = draft`,
   `experimental = false`, version = IG version, publisher per sushi-config,
   description from R3. Compose: SNOMED codes under `http://snomed.info/sct`
   with version `http://snomed.info/sct/32506021000036107`; text-only values
   under the interim CodeSystem.
5. **Interim CodeSystem** `aucdi-interim`
   (`http://aucdi.au/fhir/terminology/CodeSystem/aucdi-interim`), `status =
   draft`, `content = complete`, one concept per text-only value, code = a
   kebab-case slug of the display, prefixed by the resource id to keep codes
   unique.
6. **Pages.** For each resource, `input/intro-notes/<Type>-<id>-intro.md`
   (shown on the resource's page by the IG Publisher):
   - Provenance: "Copied from NCTS `<url>|<version>` on <date>" / "Created for
     AUCDI R3 (draft, for terminologist review)" / "Created: nearly matches
     NCTS `<url>|<version>`", with the discrepancy table (only in R3, only in
     NCTS) for near matches.
   - "Used by": each R3 group · element with section/page.
   - The R3 text for each element, quoted.
7. **Coverage page** `input/pagecontent/coverage.md` replaces `sources.md`:
   every R3 element, its kind, the resource it maps to (or why none), and the
   NCTS/created/near status. Plus NCTS run details.
8. NCTS copies keep their NCTS canonical url, version and status (an exact
   copy is not draft), even though the IG's canonical is aucdi.au.
9. `discover` reports all of this without writing; `pull` writes. `pull`
   refuses while transitive NCTS references are undecided or validation fails.
   Every run reports drift: a near candidate that now matches, a copy whose
   NCTS version moved.

### Config: `pull-config.json`

`aucdiRepo`/`aucdiRef` removed. The three ValueSet exclusions
(adverse-reaction-agent-1, clinical-finding-1, smoking-status-1) removed, since
R3 names them. SNOMED CT and LOINC exclusions kept. `include`/`pin` kept for
transitive NCTS references and version pins.

### Codes as R3 prints them (user decisions)

- **SNOMED codes are used as R3 writes them**, code and display. During
  curation each is looked up in SNOMED CT-AU. If a code is inactive, the data
  file records its replacement (from the historical associations), and the
  resource's description and page carry a note, e.g. "R3 code 12345 is
  inactive in SNOMED CT-AU; replaced by 67890 |Display|." Reviewers decide
  whether to act. A printed display that differs from the AU preferred term is
  kept, with the preferred term noted the same way (builder's reading: "as
  written" applies to the display too).
- **Values from a named non-SNOMED classification use that classification's
  real codes** (e.g. ASCED for Education summary · Highest level completed),
  looked up during curation from the classification's published source, which
  is cited in the data file. The compose uses the classification's system URI
  (the one THO or NCTS uses if there is one, otherwise the publisher's URI, noted
  as a choice). There is no CodeSystem resource for it: the description and page
  say so ("No FHIR CodeSystem backs `<system>`; codes taken from <source>").
  The data file's `codes` entries gain a `system` field for this.
- **Text-only values with no named classification** get interim codes in
  `aucdi-interim`.
- **Codes R3 prints that are not concepts at all** (Substance use summary ·
  Overall status prints the AU edition id, the core module id and an invalid
  id): a code that cannot be written as a SNOMED concept is not used; the
  value gets an interim code from its display and a note quotes what R3
  printed.

## Verification

- Every SNOMED code in the data file looked up in SNOMED CT-AU (Ontoserver)
  during curation; inactive codes and display differences recorded with notes.
  The script cannot do this against the public NCTS API.
- SUSHI build clean; IG Publisher run as far as this machine allows (local
  Jekyll is broken, a known environment problem).
- Spot-check against an earlier review: its R3 findings for 13 ValueSets are
  reproduced (e.g. adverse-reaction-severity → NCTS copy; blood pressure body
  position has 7 codes).

## Left to the builder

- Resource ids for created ValueSets (kebab-case from the element name, e.g.
  `problem-diagnosis-status`).
- How NCTS candidates are found for proposed/examples entries (title search, the
  review's findings).
- Page layout details, menu entries, README updates.
