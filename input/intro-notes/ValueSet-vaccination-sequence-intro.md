### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/ncdhc-dose-sequence-number-1|1.0.0`. Its codes were obtained by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

R3 has 0 codes not in NCTS; NCTS has 3 codes not in R3. R3 also has 4 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `vaccination-sequence-second` | Second | yes | no |
| — | text only; interim code `vaccination-sequence-booster` | Booster | yes | no |
| — | text only; interim code `vaccination-sequence-2` | 2 | yes | no |
| — | text only; interim code `vaccination-sequence-2-of-3` | 2 of 3 | yes | no |
| SNOMED CT | 255216001 | First | no | yes |
| SNOMED CT | 70905002 | Third | no | yes |
| SNOMED CT | 81170007 | Second | no | yes |

### Notes

- R3 allows this data element to be a CodeableConcept, a positive integer or a string; the examples are kept as text values.

### Used by AUCDI Release 3

- Vaccination · Sequence (section 3.44.3, page 226)

### R3 text

**Vaccination · Sequence**

> Description: The sequence of the vaccine administration within a series of administrations.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Second
> - Booster
> - 2
> - 2 of 3
>
