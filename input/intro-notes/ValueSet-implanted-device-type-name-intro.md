### Provenance

Created for AUCDI Release 3 (draft, for terminologist review).

### Notes

- R3 prints 304120007\|Cardiac pacemaker, device\| and 468063009\|Vascular stent\|, but in SNOMED CT-AU these codes are 304120007 \|Total hip replacement prosthesis\| and 468063009 \|Coated femoral stem prosthesis, modular\|. The two values are kept as text only so that the ValueSet does not carry the wrong concepts.
- R3 prints 467259007\|Implantable cardioverter defibrillator\|, 304120005\|Cochlear implant\| and 257256004\|Breast implant\|. These codes are not SNOMED CT concepts (not found in SNOMED CT-AU or the International Edition), so the three values are kept as text only.

### Used by AUCDI Release 3

- Implanted medical device summary · Device type name (section 3.21.3, page 109)

### R3 text

**Implanted medical device summary · Device type name**

> Description: Name of the implanted medical device category.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Aneurysm clip
> - Femoral head prosthesis
> - Coronary stent
> - Bone fixation devices such as screws or plates
> - Spinal cord stimulator
> - Deep brain electrical stimulation system lead
> - Deep brain electrical stimulation system pulse generator
> - Central intravenous catheter
> SNOMED CT-AU:
> - 304120007|Cardiac pacemaker, device|
> - 467259007|Implantable cardioverter defibrillator|
> - 468063009|Vascular stent|
> - 304120005|Cochlear implant|
> - 257256004|Breast implant|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Use to record a clinically recognisable name that describes the general device group, such as a ‘cardiac pacemaker’.
>
