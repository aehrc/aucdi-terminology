### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/sctau-reference-set-933754521000036106|20261130`. Its codes were obtained by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

R3 has 0 codes not in NCTS; NCTS has 4 codes not in R3. R3 also has 4 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `functional-ability-difficulty-no-difficulty` | No difficulty | yes | no |
| — | text only; interim code `functional-ability-difficulty-mild-difficulty` | Mild difficulty | yes | no |
| — | text only; interim code `functional-ability-difficulty-moderate-difficulty` | Moderate difficulty | yes | no |
| — | text only; interim code `functional-ability-difficulty-severe-difficulty` | Severe difficulty | yes | no |
| SNOMED CT | 933754211000036102 | With no difficulty | no | yes |
| SNOMED CT | 933754221000036109 | With moderate difficulty | no | yes |
| SNOMED CT | 933754231000036106 | With mild difficulty | no | yes |
| SNOMED CT | 933754241000036101 | With severe difficulty | no | yes |

### Notes

- R3 gives these values as text only. The NCTS Difficulty reference set, intended for this data element, has SNOMED CT-AU concepts for them: 933754211000036102 \|With no difficulty\|, 933754231000036106 \|With mild difficulty\|, 933754221000036109 \|With moderate difficulty\|, 933754241000036101 \|With severe difficulty\|.

### Used by AUCDI Release 3

- Functional ability · Difficulty (section 3.13.3, page 78)

### R3 text

**Functional ability · Difficulty**

> Description: The degree of challenge experienced by an individual when independently performing the activity.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following value set is proposed for binding to this data element:
> - No difficulty
> - Mild difficulty
> - Moderate difficulty
> - Severe difficulty
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Difficulty may be self-reported and/or observed during the assessment.
> - Increased time or effort beyond that typically required to perform the activity without human assistance may indicate difficulty, even where assistive devices are used.
> - Any degree of difficulty may affect the completeness, safety, or consistency of performance of the activity.
> - Recording the degree of difficulty may support assessment of functional support or adaptation requirements.
> - Definitions:
>   - ‘No difficulty’ - The individual experiences no difficulty when performing the activity.
>   - ‘Mild difficulty’ - The individual experiences a low degree of difficulty when performing the activity.
>   - ‘Moderate difficulty’ - The individual experiences a significant degree of difficulty when performing the activity.
>   - ‘Severe difficulty’ - The individual experiences a high degree of difficulty when performing the activity.
> - ‘Ability’ and ‘Difficulty’ represent complementary components of the functional ability assessment. Recording a value for ‘Difficulty’ is not applicable where ‘Ability’ has previously been recorded as ‘Unable’.
>
