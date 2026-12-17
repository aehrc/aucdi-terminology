### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/clinical-finding-1|1.0.2`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Adverse reaction risk summary · Adverse reaction event summary: Manifestation (section 3.1.3, page 32)

### R3 text

**Adverse reaction risk summary · Adverse reaction event summary: Manifestation**

> Description: Symptom, sign or diagnosis observed or associated with the reaction.
> Code system/value set: The Clinical Finding value set published by the NCTS is recommended for binding to this data element. It includes all clinical findings within SNOMED CT-AU that could manifest as the result of an adverse reaction.
> Examples: SNOMED CT-AU:
> - 247472004|Hives|
> - 267038008|Oedema|
> - 62315008|Diarrhoea|
> - 422587007|Nausea|
> - 39579001|Anaphylaxis|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element has multiple occurrences to allow the recording of more than one manifestation per substance.
> - It should be possible to record the absence of a reaction upon re-exposure to a substance, even when a prior adverse reaction event has been documented. Such instances may prompt further investigation to confirm or refute the previously assumed causal relationship.
>
