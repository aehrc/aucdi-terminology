### Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/imaging-anatomic-region-of-interest-1|1.0.0`.

R3 has 11 codes not in NCTS; NCTS has 13 codes not in R3.

| System | Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- | --- |
| SNOMED CT | 1268766000 | Vascular structure of right kidney | yes | no |
| SNOMED CT | 1354735001 | Structure of bone of left ninth rib | yes | no |
| SNOMED CT | 264051006 | Gastrojejunal junction | yes | no |
| SNOMED CT | 305002009 | Hip joint cavity | yes | no |
| SNOMED CT | 362908009 | Right hip joint structure | yes | no |
| SNOMED CT | 57034009 | Structure of aortic arch | yes | no |
| SNOMED CT | 78067005 | Placental structure | yes | no |
| SNOMED CT | 80248007 | Structure of left breast | yes | no |
| SNOMED CT | 81745001 | Eye structure | yes | no |
| SNOMED CT | 89837001 | Urinary bladder structure | yes | no |
| SNOMED CT | 9736006 | Structure of right wrist | yes | no |
| SNOMED CT | 122494005 | Structure of cervical vertebral column | no | yes |
| SNOMED CT | 122495006 | Structure of thoracic vertebral column | no | yes |
| SNOMED CT | 122496007 | Structure of lumbar vertebral column | no | yes |
| SNOMED CT | 12921003 | Structure of pelvis | no | yes |
| SNOMED CT | 38266002 | Entire body as a whole | no | yes |
| SNOMED CT | 45048000 | Structure of neck | no | yes |
| SNOMED CT | 51185008 | Structure of thorax | no | yes |
| SNOMED CT | 53120007 | Structure of upper limb | no | yes |
| SNOMED CT | 61685007 | Structure of lower limb | no | yes |
| SNOMED CT | 69536005 | Structure of head | no | yes |
| SNOMED CT | 76752008 | Structure of breast | no | yes |
| SNOMED CT | 80891009 | Structure of heart | no | yes |
| SNOMED CT | 818983003 | Structure of abdomen | no | yes |

### Notes

- 305002009 \|Hip joint cavity\|: SNOMED CT-AU preferred term: Structure of hip joint cavity.
- 81745001 \|Eye structure\|: SNOMED CT-AU preferred term: Structure of eye proper.
- 362908009 \|Right hip joint structure\|: SNOMED CT-AU preferred term: Structure of right hip joint.
- 89837001 \|Urinary bladder structure\|: SNOMED CT-AU preferred term: Structure of urinary bladder.

### Used by AUCDI Release 3

- Medical imaging request · Target body site (section 3.27.3, page 136)

### R3 text

**Medical imaging request · Target body site**

> Description: Identification of the area of the body targeted for the imaging test, including laterality.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples: SNOMED CT-AU:
> - 305002009|Hip joint cavity|
> - 78067005|Placental structure|
> - 57034009|Structure of aortic arch|
> - 1354735001|Structure of bone of left ninth rib|
> - 80248007|Structure of left breast|
> - 1268766000|Vascular structure of right kidney|
> - 81745001|Eye structure|
> - 362908009|Right hip joint structure|
> - 9736006|Structure of right wrist|
> - 89837001|Urinary bladder structure|
> - 264051006|Gastrojejunal junction|
> Considerations:
> - Coding with a terminology is recommended, including the use of terms precoordinated with laterality where relevant. Free text entry should only be permitted if no appropriate coded value is available.
> - This data element allows multiple occurrences to enable the user to record more than one body site for the selected modality if required.
>
