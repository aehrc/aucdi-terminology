This guide holds the terminology resources for
[AUCDI](https://github.com/aehrc/aucdi-ig) (Australian Clinical Data for
Interoperability) Release 3. They are generated from a curated data file that
records, for each R3 data element, what the R3 specification says about its
value set.

* **NCTS copy (named by R3).** Where R3 names a published ValueSet in the
  [National Clinical Terminology Service (NCTS)](https://www.healthterminologies.gov.au/),
  that ValueSet is **copied unchanged** (same canonical URL, version and
  status). This is R3's own choice.
* **NCTS copy (R3 values match exactly).** Where R3 lists its own values and an
  NCTS ValueSet has exactly those values, the NCTS ValueSet is **copied
  unchanged** instead of creating a draft. This match is the generator's
  judgement, not R3's, and is worth a terminologist's check, especially where
  R3's values were given as examples only.
* **NCTS copy (referenced).** NCTS ValueSets that a copied ValueSet builds on
  are copied unchanged too, so that the copies can be expanded.
* **Created (draft).** Where R3 lists values with no matching NCTS ValueSet, a
  new **draft** ValueSet is created for terminologist review.
* **Created (draft); nearest NCTS differs.** Where an NCTS ValueSet is close to
  R3's values but not the same (a "near" match), a draft ValueSet is still
  created from R3's values, and its page lists the differences from the nearest
  NCTS ValueSet.
* **Interim codes.** Values that R3 prints as text only, or with codes that are
  not valid concepts, are given interim codes in the draft
  [AUCDI interim CodeSystem](CodeSystem-aucdi-interim.html) until a proper code
  is agreed. Its page lists them by ValueSet.
* Each resource has a provenance note, and the [R3 coverage](coverage.html)
  page lists every data element with its outcome.

SNOMED CT and LOINC are not included. The content is regenerated with
`scripts/pull_terminology.py`; see the project README.
