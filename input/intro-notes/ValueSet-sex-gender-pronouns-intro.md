### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/australian-pronouns-1|1.0.0`.

R3 has 0 codes not in NCTS; NCTS has 7 codes not in R3. R3 also has 3 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `sex-gender-pronouns-she-her-hers-herself` | she/her/hers/herself | yes | no |
| — | text only; interim code `sex-gender-pronouns-they-them-their-theirs-themselves` | they/them/their/theirs/themselves | yes | no |
| — | text only; interim code `sex-gender-pronouns-xe-xem-xyr-ze-hir-hirs-and-ey-em-eir` | xe/xem/xyr, ze/hir/hirs, and ey/em/eir | yes | no |
| http://loinc.org | LA29518-0 | he/him/his/his/himself | no | yes |
| http://loinc.org | LA29519-8 | she/her/her/hers/herself | no | yes |
| http://loinc.org | LA29520-6 | they/them/their/theirs/themselves | no | yes |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | asked-declined | Asked But Declined | no | yes |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | asked-unknown | Asked But Unknown | no | yes |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | not-asked | Not Asked | no | yes |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | unknown | Unknown | no | yes |

### Notes

- R3's examples end with list punctuation ('she/her/hers/herself;', 'they/them/their/theirs/themselves; or'), which is left out of the values. The third example, 'xe/xem/xyr, ze/hir/hirs, and ey/em/eir', names three groups of pronouns and is kept as one value as printed.

### Used by AUCDI Release 3

- Sex and gender summary · Pronoun/s (section 3.40.3, page 208)

### R3 text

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
