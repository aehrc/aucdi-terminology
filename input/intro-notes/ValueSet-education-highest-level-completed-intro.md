### Provenance

Created for AUCDI Release 3 (draft, for terminologist review).

No FHIR CodeSystem backs `https://www.abs.gov.au/statistics/classifications/australian-standard-classification-education-asced/2001/level-education-structure-and-definitions`; codes taken from ABS 1272.0 Australian Standard Classification of Education (ASCED), 2001, Table 1 Level of Education classification (structures workbook released 29 September 2015).

### Notes

- No THO or NCTS system URI exists for ASCED; the ABS Level of Education page URI was chosen as the system.
- Each R3 label is coded at the ASCED level that matches it: narrow levels 11 and 12 for the two postgraduate degrees, broad levels 2 to 8 for the rest.
- 11 \|Doctorate degree\|: ASCED Level of Education 11 \|Doctoral Degree Level\|.
- 12 \|Master degree\|: ASCED Level of Education 12 \|Master Degree Level\|.
- 2 \|Graduate diploma or certificate\|: ASCED Level of Education 2 \|Graduate Diploma and Graduate Certificate Level\|.
- 3 \|Bachelor degree\|: ASCED Level of Education 3 \|Bachelor Degree Level\|.
- 4 \|Diploma or Advanced diploma\|: ASCED Level of Education 4 \|Advanced Diploma and Diploma Level\|.
- 5 \|Certificate I, II, III or IV\|: ASCED Level of Education 5 \|Certificate Level\|.
- 6 \|Junior or Senior secondary education\|: ASCED Level of Education 6 \|Secondary Education\|.
- 7 \|Primary education\|: ASCED Level of Education 7 \|Primary Education\|.
- 8 \|Pre-primary education\|: ASCED Level of Education 8 \|Pre-primary Education\|.

### Used by AUCDI Release 3

- Education summary · Highest level completed (section 3.7.3, page 55)

### R3 text

**Education summary · Highest level completed**

> Description: A classification of the most advanced degree, certification or level of schooling an individual has obtained.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only
> Examples: Australian Standard Classification of Education (ASCED):
> - Doctorate degree
> - Master degree
> - Graduate diploma or certificate
> - Bachelor degree
> - Diploma or Advanced diploma
> - Certificate I, II, III or IV
> - Junior or Senior secondary education
> - Primary education
> - Pre-primary education
> Note: The ASCED classification can provide further granularity if required.
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>
