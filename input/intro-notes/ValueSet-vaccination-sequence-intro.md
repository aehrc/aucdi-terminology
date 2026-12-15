## Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/ncdhc-dose-sequence-number-1|1.0.0`, fetched 2026-12-15.

The nearest NCTS ValueSet differs from the R3 list (differences only):

| Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- |
| 255216001 | First | no | yes |
| 70905002 | Third | no | yes |
| 81170007 | Second | no | yes |

## Notes

- R3 allows this data element to be a CodeableConcept, a positive integer or a string; the examples are kept as text values.

## Used by AUCDI Release 3

- Vaccination · Sequence (section 3.44.3, page 226)

## R3 text

**Vaccination · Sequence**

> Description: The sequence of the vaccine administration within a series of administrations.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Second
> - Booster
> - 2
> - 2 of 3
>
