## Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/australian-pronouns-1|1.0.0`, fetched 2026-12-15.

The nearest NCTS ValueSet differs from the R3 list (differences only):

| Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- |
| LA29518-0 |  | no | yes |
| LA29519-8 |  | no | yes |
| LA29520-6 |  | no | yes |
| asked-declined |  | no | yes |
| asked-unknown |  | no | yes |
| not-asked |  | no | yes |
| unknown |  | no | yes |

## Notes

- R3's examples end with list punctuation ('she/her/hers/herself;', 'they/them/their/theirs/themselves; or'), which is left out of the values. The third example, 'xe/xem/xyr, ze/hir/hirs, and ey/em/eir', names three groups of pronouns and is kept as one value as printed.

## Used by AUCDI Release 3

- Sex and gender summary · Pronoun/s (section 3.40.3, page 208)

## R3 text

**Sex and gender summary · Pronoun/s**

> Description: Pronouns specified by the individual.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - she/her/hers/herself;
> - they/them/their/theirs/themselves; or
> - xe/xem/xyr, ze/hir/hirs, and ey/em/eir
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - To be used when speaking directly to the individual or referring to the individual in written documentation.
> - This data element has multiple occurrences to allow the recording of more than one group of pronouns to be used.
>
