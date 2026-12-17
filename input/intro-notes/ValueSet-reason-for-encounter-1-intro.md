### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/reason-for-encounter-1|1.0.0`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Encounter · Reason for encounter (section 3.8.3, page 59)
- Procedure · Clinical indication (section 3.35.3, page 181)

### R3 text

**Encounter · Reason for encounter**

> Description: The reason for initiating a healthcare encounter or contact by an individual, as recorded by the clinician during or after the encounter.
> Code system/value set: The Reason For Encounter value set published by the NCTS is recommended for binding to this data element. It is a broad SNOMED CT-AU value set including (most) procedures, clinical findings, situation with explicit context, and event concepts.
> Examples: SNOMED CT-AU:
> - 267036007|Dyspnoea|
> - 30549001|Removal of suture|
> - 171351004|Driving license medical examination|
> - 183517000|Referral to paediatrician|
> - 18876004|Pain in finger|
> - 418399005|Motor vehicle accident|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Use to record one or more reasons an individual initiated a healthcare encounter, recorded by the clinician during or after the encounter.
> - The reason may be for clinical, social, or administrative purposes.
> - ‘Reason for Encounter’ is a common phrase used in clinical practice; however, the term is often used in one of two ways - one that refers to an administrative category for the provision of healthcare and the other that reflects clinical or social problems that motivate individuals to seek healthcare.
> - Not to be used as a de facto diagnosis by the clinician or a conclusion at the end of an encounter.
> - Not to be used as the ‘reason for booking’ of any healthcare encounter by the individual before the commencement of the encounter.
>

**Procedure · Clinical indication**

> Description: The clinical symptom, sign or diagnosis that necessitates the procedure.
> Code system/value set: The Reason For Encounter value set published by the NCTS is recommended for binding to this data element. It is a broad reference set including (most) clinical findings, situation with explicit context, and event concepts.
> Examples: SNOMED CT-AU:
> - 102587001|Acute Chest Pain|
> - 59848001|Obstructive jaundice|
> - 33261009|Abscess of tonsil|
> - 80201000119103|Atypical pigmented lesion|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element has multiple occurrences to allow the recording of more than one clinical indication per procedure.
>
