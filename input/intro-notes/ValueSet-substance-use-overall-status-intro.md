### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/sctau-reference-set-933536911000036100|20261130`. Its codes were obtained by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

R3 has 0 codes not in NCTS; NCTS has 3 codes not in R3. R3 also has 3 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `substance-use-overall-status-lifetime-non-user-of-substance` | Lifetime non-user of substance | yes | no |
| — | text only; interim code `substance-use-overall-status-current-drug-user` | Current drug-user | yes | no |
| — | text only; interim code `substance-use-overall-status-former-user-of-substance` | Former user of substance | yes | no |
| SNOMED CT | 1479901000168104 | Lifetime non-user of substance | no | yes |
| SNOMED CT | 361055000 | Misuser of substance | no | yes |
| SNOMED CT | 44870007 | Former substance user | no | yes |

### Notes

- R3 prints 32506021000036107\|Lifetime non-user of substance\|, 90000000000020700\|Current drug-user\| and 900000000000207008\|Former user of substance\|. This is an error in R3: 32506021000036107 and 900000000000207008 are SNOMED CT module concepts (\|SNOMED Clinical Terms Australian extension\| and \|SNOMED CT core\|), and 90000000000020700 is not a SNOMED CT concept (not found in SNOMED CT-AU or the International Edition). The three values are kept as text only.
- Likely intended SNOMED CT-AU concepts: 1479901000168104 \|Lifetime non-user of substance\|, 417284009 \|Current substance user\| and 44870007 \|Former substance user\|. The NCTS Substance use status reference set has 1479901000168104, 44870007 and 361055000 \|Misuser of substance\|.

### Used by AUCDI Release 3

- Substance use summary · Overall status (section 3.41.3, page 213)

### R3 text

**Substance use summary · Overall status**

> Description: Statement about current use of the substance, for all forms and all routes of administration.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following SNOMED CT-AU value set is proposed for binding to this data element:
> - 32506021000036107|Lifetime non-user of substance|
> - 90000000000020700|Current drug-user|
> - 900000000000207008|Former user of substance|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - It is not expected that clinicians will need to record ‘Lifetime non-user’ against one or more substances as part of routine clinical documentation, as it typically provides limited clinical value. However, in certain situations, recording ‘non-use’ as a clinically relevant negative may be important—for instance, to confirm that a patient who uses one substance is not using a related or commonly associated one.
>
