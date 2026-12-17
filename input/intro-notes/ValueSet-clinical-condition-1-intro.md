### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/clinical-condition-1|1.0.2`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Goal · Clinical indication (section 3.14.3, page 82)
- Health assessment · Clinical indication (section 3.17.3, page 94)
- Problem/Diagnosis summary · Problem/Diagnosis name (section 3.34.3, page 172)

### R3 text

**Goal · Clinical indication**

> Description: The health issue, symptom, sign, problem, or diagnosis intended to be impacted by achieving the goal.
> Code system/value set: The Clinical Condition value set published by the NCTS is recommended for binding to this data element. It includes all members of the Problem/Diagnosis reference set in SNOMED CT-AU and most subtypes of:
> - 272379006|Event|
> - 243796009|Situation with explicit context|
> - 404684003|Clinical Finding|
> Examples: SNOMED CT-AU:
> - 195967001|Asthma|
> - 46635009|Diabetes Mellitus Type 1|
> - 102587001|Acute Chest Pain|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element has multiple occurrences to allow the recording of more than one clinical indication per goal.
>

**Health assessment · Clinical indication**

> Description: The health issue, symptom, sign, problem or diagnosis that prompted the health assessment.
> Code system/value set: The Clinical Condition value set published by the NCTS is recommended for binding to this data element. It includes all members of the Problem/Diagnosis reference set in SNOMED CT-AU and most subtypes of:
> - 272379006|Event|
> - 243796009|Situation with explicit context|
> - 404684003|Clinical Finding|
> Examples: SNOMED CT-AU:
> - 195967001|Asthma|
> - 46635009|Diabetes Mellitus Type 1|
> - 102587001|Acute Chest Pain|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element has multiple occurrences to allow the recording of more than one clinical indication per health issue.
>

**Problem/Diagnosis summary · Problem/Diagnosis name**

> Description: Identification of the problem or diagnosis by name.
> Code system/value set: The Clinical Condition value set published by the NCTS is recommended for binding to this data element. It includes all members of the Problem/Diagnosis reference set in SNOMED CT-AU and includes (most) subtypes of:
> - 272379006|Event|
> - 243796009|Situation with explicit context|
> - 404684003|Clinical Finding|
> Examples: SNOMED CT-AU:
> - 195967001|Asthma|
> - 46635009|Diabetes Mellitus Type 1|
> - 11687002|Gestational diabetes mellitus|
> - 34430009|Rupture of uterus|
> - 13746004|Bipolar disorder|
> - 307608006|Ewing's sarcoma of bone|
> - 254837009|Malignant neoplasm of breast|
> - 44465007|Sprain of ankle|
> - 112981000119107|Bilateral osteoarthritis of knees|
> - 238575004|Allergic contact dermatitis|
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>
