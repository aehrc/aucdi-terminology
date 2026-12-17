### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/sctau-reference-set-933893201000036105|20261130`. Its codes were obtained by expanding the NCTS ValueSet on https://r4.ontoserver.csiro.au/fhir (SNOMED CT-AU 20261130).

R3 has 0 codes not in NCTS; NCTS has 1 code not in R3. R3 also has 5 values as text only.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| — | text only; interim code `tobacco-smoking-type-roll-your-own-cigarettes` | Roll-your-own cigarettes | yes | no |
| — | text only; interim code `tobacco-smoking-type-cigarillos` | Cigarillos | yes | no |
| — | text only; interim code `tobacco-smoking-type-bidis` | Bidis | yes | no |
| — | text only; interim code `tobacco-smoking-type-kreteks` | Kreteks | yes | no |
| — | text only; interim code `tobacco-smoking-type-waterpipe-includes-hookah-shisha-bong-narguileh-hubble-bubble-etc` | Waterpipe (includes hookah, shisha, bong, narguileh, hubble-bubble, etc) | yes | no |
| SNOMED CT | 722495000 | Hookah pipe | no | yes |

### Notes

- R3's text examples end with list punctuation ('Roll-your-own cigarettes,', 'Kreteks, or', 'Waterpipe (…, etc).'), which is left out of the values.
- 35001000087102 \|Smoking Pipe\|: SNOMED CT-AU preferred term: Smoking pipe.

### Used by AUCDI Release 3

- Tobacco smoking summary · Per type: Type (section 3.42.3, page 218)

### R3 text

**Tobacco smoking summary · Per type: Type**

> Description: The type of tobacco smoked by the individual.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Roll-your-own cigarettes,
> - Cigarillos,
> - Bidis,
> - Kreteks, or
> - Waterpipe (includes hookah, shisha, bong, narguileh, hubble-bubble, etc).
> SNOMED CT-AU
> - 722496004|Cigarette|
> - 722497008|Cigar|
> - 35001000087102|Smoking Pipe|
>
