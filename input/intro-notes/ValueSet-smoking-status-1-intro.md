### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/smoking-status-1|1.0.0`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Tobacco smoking summary · Overall status (section 3.42.3, page 217)
- Tobacco smoking summary · Per type: Status (section 3.42.3, page 219)

### R3 text

**Tobacco smoking summary · Overall status**

> Description: Statement about current smoking habits for all types of tobacco.
> Code system/value set: The Smoking Status value set published by the NCTS is recommended for binding to this data element. It includes concepts from SNOMED CT-AU that may be used to represent an individual’s current behaviour of tobacco smoking.
> Examples: SNOMED CT-AU:
> - 266919005|Lifetime non-smoker|
> - 77176002|Current smoker|
> - 8517006|Former smoker|
> Considerations: Some proposed value sets for ‘Smoking status’ also include values such as ‘Occasional smoker’ or ‘Heavy tobacco smoker’. However, these values represent complementary data elements about the frequency of smoking or the amount smoked. In this context, these values relate to other clinical concepts which may be represented in future releases for this data group.
>

**Tobacco smoking summary · Per type: Status**

> Description: Statement about current smoking behaviour for the specified ‘Type’ of tobacco.
> Code system/value set: The Smoking Status value set published by the NCTS is recommended for binding to this data element. It includes concepts from SNOMED CT-AU that may be used to represent an individual’s current behaviour of tobacco smoking for the selected type of tobacco.
> Examples: SNOMED CT-AU:
> - 266919005|Lifetime non-smoker|
> - 77176002|Current Smoker|
> - 8517006|Ex Smoker|
> Considerations: Some proposed value sets for ‘Smoking status’ also include values such as ‘Occasional smoker’ or ‘Heavy tobacco smoker’. However, these values are not included in this value set as they represent complementary data elements about the frequency of smoking, or the amount smoked.
>
