## Provenance

Created for AUCDI Release 3 (draft, for terminologist review). The nearest NCTS candidate is `https://healthterminologies.gov.au/fhir/ValueSet/imaging-anatomic-region-of-interest-1|1.0.0`, fetched 2026-12-15.

The nearest NCTS ValueSet differs from the R3 list (differences only):

| Code | Display | In R3 | In NCTS |
| --- | --- | --- | --- |
| 1268766000 | Vascular structure of right kidney | yes | no |
| 1354735001 | Structure of bone of left ninth rib | yes | no |
| 264051006 | Gastrojejunal junction | yes | no |
| 305002009 | Hip joint cavity | yes | no |
| 362908009 | Right hip joint structure | yes | no |
| 57034009 | Structure of aortic arch | yes | no |
| 78067005 | Placental structure | yes | no |
| 80248007 | Structure of left breast | yes | no |
| 81745001 | Eye structure | yes | no |
| 89837001 | Urinary bladder structure | yes | no |
| 9736006 | Structure of right wrist | yes | no |
| 122494005 |  | no | yes |
| 122495006 |  | no | yes |
| 122496007 |  | no | yes |
| 12921003 |  | no | yes |
| 38266002 |  | no | yes |
| 45048000 |  | no | yes |
| 51185008 |  | no | yes |
| 53120007 |  | no | yes |
| 61685007 |  | no | yes |
| 69536005 |  | no | yes |
| 76752008 |  | no | yes |
| 80891009 |  | no | yes |
| 818983003 |  | no | yes |

## Notes

- SNOMED CT-AU preferred term: Structure of hip joint cavity.
- SNOMED CT-AU preferred term: Structure of eye proper.
- SNOMED CT-AU preferred term: Structure of right hip joint.
- SNOMED CT-AU preferred term: Structure of urinary bladder.

## Used by AUCDI Release 3

- Medical imaging request · Target body site (section 3.27.3, page 136)

## R3 text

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
