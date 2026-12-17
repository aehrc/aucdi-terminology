### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/sctau-reference-set-933705241000036108|20261130`. R3 lists its own values for the element(s) below; they match this NCTS ValueSet exactly, so it is copied instead of creating a draft ValueSet. Matched by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

### Used by AUCDI Release 3

- Functional ability · Ability (section 3.13.3, page 77)

### R3 text

**Functional ability · Ability**

> Description: The assessed ability to perform the identified activity independently.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following SNOMED CT-AU value set is proposed for binding to this data element:
> - 371150009|Able|
> - 933652251000036103|Partially able|
> - 371151008|Unable|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Definitions:
>   - ‘Able’ - The individual can independently perform the entire activity at the time of assessment.
>   - ‘Partially able’ - The individual can independently perform part, but not all, of the activity at the time of assessment.
>   - ‘Unable’ - The individual cannot independently perform any part of the activity at the time of assessment.
> - An individual may be able to independently perform the activity and still experience difficulty. The degree of difficulty is recorded separately using the ‘Difficulty’ data element.
> - ‘Ability’ and ‘Difficulty’ represent complementary components of the functional ability assessment. Recording a value for ‘Difficulty’ is not applicable where ‘Ability’ has been recorded as ‘Unable’.
>
