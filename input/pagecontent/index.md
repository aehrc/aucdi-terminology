This guide holds the terminology resources for
[AUCDI](https://github.com/aehrc/aucdi-ig) (Australian Clinical Data for
Interoperability) Release 3. They are generated from a curated data file that
records, for each R3 data element, what the R3 specification says about its
value set.

* Where the R3 specification points to a published ValueSet in the
  [National Clinical Terminology Service (NCTS)](https://www.healthterminologies.gov.au/),
  the ValueSet is **copied unchanged** (same canonical URL, version and status).
  The same applies when values proposed by R3 match an NCTS ValueSet exactly.
* Where R3 proposes values with no published NCTS ValueSet (or the NCTS candidate
  differs), a new **draft** ValueSet is created for terminologist review. Values
  with no SNOMED CT code yet are held in an interim CodeSystem.
* Each resource has a provenance note, and the [R3 coverage](coverage.html)
  page lists every data element with its outcome.

SNOMED CT and LOINC are not included. The content is regenerated with
`scripts/pull_terminology.py`; see the project README.
