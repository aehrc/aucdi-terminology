## Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/adverse-reaction-severity-1|1.0.0` on 2026-12-15.

## Used by AUCDI Release 3

- Adverse reaction risk summary · Adverse reaction event summary - Severity of reaction (section 3.1.3, page 33)

## R3 text

**Adverse reaction risk summary · Adverse reaction event summary - Severity of reaction**

> Adverse       Description         Clinical evaluation of the overall impact of a reaction
> reaction                          event, taking into account all associated manifestations.
> event
> summary:      Use cases           Patient Summary
> Severity of   Occurrence          Optional, single occurrence
> reaction
>               Data type           Coding
>               Code system/value   The Adverse Reaction Severity value set published by the
>               set                 NCTS is recommended for binding to this data element.
>               Examples            SNOMED CT-AU:
>                                       •      255604002|Mild|
>                                       •      6736007|Moderate|
>                                       •      24484000|Severe|
>               Alternative names   Severity
>               Considerations      In clinical practice, severity is assessed based on the
>                                   impact of the identified manifestation/s, such as
>                                   distinguishing the relative impact of a mild, moderate, or
>                                   severe rash. The term 'severity' serves only as a qualifier
>                                   for the manifestation/s and is not meant to compare
>                                   impact or suggest equivalency between different
>                                   manifestations, such as between a severe rash and a
>                                   severe asthma attack.
>
