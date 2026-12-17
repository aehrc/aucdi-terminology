### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/sctau-reference-set-933849741000036108|20261130`. R3 lists its own values for the element(s) below; they match this NCTS ValueSet exactly, so it is copied instead of creating a draft ValueSet. Matched by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

### Used by AUCDI Release 3

- Adverse reaction risk summary · Criticality (section 3.1.3, page 29)

### R3 text

**Adverse reaction risk summary · Criticality**

> Description: An assessment of the potential risk of critical system organ damage or life-threatening consequence.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following SNOMED CT-AU value set is proposed for binding to this data element:
> - 723505004|Low risk|
> - 723509005|High risk|
> Considerations:
> - Definitions:
>   - ‘Low risk’ - Exposure to substance unlikely to result in critical organ damage or life-threatening consequence. Future exposure to the identified 'Substance' should be considered a relative contraindication in normal clinical circumstances.
>   - ‘High risk’ - Exposure to substance may result in critical organ damage or life-threatening consequence. Future exposure to the identified 'Substance' should be considered an absolute contraindication in normal clinical circumstances.
> - Adverse reactions to a substance are recorded in a health record to reduce the risk of re-exposure and a subsequent recurrence, or a more severe manifestation, of the reaction. In this context, the default criticality for all adverse reaction entries should be considered 'Low', reflecting a non-zero risk of recurrence on re-exposure, and with the potential for escalation to 'High' for individuals where prior reaction manifestations justify additional caution. Values such as 'Indeterminate' or 'Unable to assess', which are represented in some value sets, are therefore clinically redundant and have not been included in this value set.
>
