### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/reason-for-request-1|1.0.1`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Medical imaging request · Clinical indication (section 3.27.3, page 138)
- Pathology test request · Clinical indication (section 3.30.3, page 157)
- Service request · Clinical indication (section 3.39.3, page 199)

### R3 text

**Medical imaging request · Clinical indication**

> Description: The symptom, sign or diagnosis that prompts the need for the requested service.
> Code system/value set: The Reason for Request value set published by the NCTS is recommended for binding to this data element. It is a broad reference set including clinical findings, procedures, situation with explicit context, and event concepts.
> Examples: SNOMED CT-AU:
> - 267039000|Swollen ankle|
> - 316761000119109|Pain of left forearm|
> - 64766004|Ulcerative colitis|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element allows multiple occurrences to enable the user to record more than one response if required.
>

**Pathology test request · Clinical indication**

> Description: The symptom, sign or diagnosis that prompts the need for the requested service.
> Code system/value set: The Reason for Request value set published by the NCTS is recommended for binding to this data element. It is a broad reference set including clinical findings, procedures, situation with explicit context, and event concepts.
> Examples: SNOMED CT-AU:
> - 29857009|Chest pain|
> - 44054006|Type 2 diabetes mellitus|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element allows multiple occurrences to enable the user to record more than one response if required.
>

**Service request · Clinical indication**

> Description: The symptom, sign or diagnosis that prompts the need for the requested service.
> Code system/value set: The Reason for Request value set published by the NCTS is recommended for binding to this data element. It is a broad reference set including clinical findings, procedures, situation with explicit context, and event concepts.
> Examples: SNOMED CT-AU:
> - 46635009|Type 1 diabetes mellitus|
> - 87433001|Pulmonary emphysema|
> - 418399005|Motor vehicle accident|
> - 275109007|FH: Bowel cancer|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element has multiple occurrences to allow the recording of more than one clinical indication per service request.
>
