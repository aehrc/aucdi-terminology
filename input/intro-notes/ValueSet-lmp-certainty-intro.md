### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/ncdhc-certainty-of-menstrual-cycle-1|1.0.0`. Its codes were obtained by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

R3 has 0 codes not in NCTS; NCTS has 2 codes not in R3. R3 also has 2 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `lmp-certainty-certain` | Certain | yes | no |
| — | text only; interim code `lmp-certainty-uncertain` | Uncertain | yes | no |
| SNOMED CT | 17162000 | Certain | no | yes |
| SNOMED CT | 64957009 | Uncertain | no | yes |

### Notes

- R3 gives these values as text only. The NCTS NCDHC Certainty Of Menstrual Cycle value set (status draft), which covers the certainty of the last menstrual period, has SNOMED CT-AU concepts for them: 17162000 \|Certain\|, 64957009 \|Uncertain\|.

### Used by AUCDI Release 3

- Last Menstrual Period (LMP) assertion · Certainty (section 3.22.3, page 117)

### R3 text

**Last Menstrual Period (LMP) assertion · Certainty**

> Description: The level of certainty that the recorded ‘Date of onset’ accurately represents the onset of the last menstrual period.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following value set is proposed for binding to this data element:
> - Certain
> - Uncertain
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Definitions:
>   - ‘Certain’ - The recorded date is considered to accurately represent the onset of the last menstrual period.
>   - ‘Uncertain’ - The recorded date may not accurately represent the onset of the last menstrual period.
>
