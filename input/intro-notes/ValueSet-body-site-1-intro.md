### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/body-site-1|1.0.2`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Implanted medical device summary · Body site (section 3.21.3, page 110)
- Implanted medical device summary · Specific implanted device details: Implant body site (section 3.21.3, page 112)
- Problem/Diagnosis summary · Body site (section 3.34.3, page 173)
- Procedure · Body site (section 3.35.3, page 181)

### R3 text

**Implanted medical device summary · Body site**

> Description: Identification of the body structure or anatomical region providing overall anatomical context for implants of the identified device type.
> Code system/value set: The Body Site value set published by the NCTS is recommended for binding to this data element. It is a subset of the SNOMED CT-AU Body structure hierarchy and includes anatomical structures (including acquired structures) with laterality, but excludes morphologic abnormalities and cellular or intercellular structures.
> Examples: SNOMED CT-AU:
> - 362907004|Left hip joint structure|
> - 362908009|Right hip joint structure|
> - 73056007|Structure of right breast|
> - 80248007|Structure of left breast|
> - 771318003|Structure of left half of chest wall|
> - 771319006|Structure of right half of chest wall|
> Considerations: This data element is used to distinguish different implant summary records for the same or similar ‘Device type name’ where they relate to different but equivalent body sites, for example separate left and right hip replacements. It also supports continuity of implant history at the same general ‘Body site’, even where the precise ‘Implant body site’ varies slightly between procedures, for example across successive replacement devices implanted at slightly different locations over time.
> This data element is optional and may be omitted where the precise ‘Implant body site’ recorded within the ‘Implanted device event summary’ group provides sufficient detail without further qualification.
>

**Implanted medical device summary · Specific implanted device details: Implant body site**

> Description: Identification of the specific body structure or anatomical location where an individual device was implanted for this implant event.
> Code system/value set: The Body Site value set published by the NCTS is recommended for binding to this data element. It is a subset of the SNOMED CT-AU Body structure hierarchy and includes anatomical structures (including acquired structures) with laterality, but excludes morphologic abnormalities and cellular or intercellular structures.
> Examples:
> - 5cm below clavicle, mid clavicular line
> SNOMED CT-AU:
> - 110494001|Upper inner quadrant of right breast|
> - 773967001|Structure of head of right femur|
> - 90219004|Coronary sinus|
> - 11279006|Circle of Willis|
> - 59438005|Anterior descending branch of left coronary artery|
> - 48345005|Superior vena cava|
> - 110682001|Structure of right basal nucleus|
> - 68505006|Structure of left lower quadrant of abdomen|
> - 280398008|Dorsal extradural space|
>

**Problem/Diagnosis summary · Body site**

> Description: The anatomical location or body structure where the problem or diagnosis is manifested including laterality.
> Code system/value set: The Body Site value set published by the NCTS is recommended for binding to this data element. It is a subset of the SNOMED CT-AU Body structure hierarchy and includes anatomical structures (including acquired structures) with laterality, but excludes morphologic abnormalities and cellular or intercellular structures.
> Examples: SNOMED CT-AU:
> - 761920005|Bone structure of shaft of right humerus|
> - 51636004|Left ankle|
> - 38033009|Amputation stump|
> - 110501003|Upper outer quadrant of left breast|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Specification of ‘Body site’ is recommended when it is necessary to provide additional clarity about the Problem/Diagnosis and the ‘Problem/Diagnosis name’ does not include or imply a specific body site.
> - This data element has multiple occurrences to allow the recording of more than one body site for each problem or diagnosis - for example, to record multiple skin sites affected by a rash.
>

**Procedure · Body site**

> Description: The anatomical location or body structure where the procedure was performed.
> Code system/value set: The Body Site value set published by the NCTS is recommended for binding to this data element. It is a subset of the SNOMED CT-AU Body structure hierarchy and includes anatomical structures (including acquired structures) with laterality but excludes morphologic abnormalities and cellular or intercellular structures.
> Examples: SNOMED CT-AU:
> - 761920005|Bone structure of shaft of right humerus|
> - 51636004|Left ankle|
> - 38033009|Amputation stump|
> - 110501003|Upper outer quadrant of left breast|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Specification of ‘Body site’ is only required when the ‘Procedure name’ does not include or imply a specific body site.
> - This data element has multiple occurrences to allow the recording of more than one body site for each named procedure - for example, to record multiple related skin sites requiring excision of pigmented lesions in one procedure.
>
