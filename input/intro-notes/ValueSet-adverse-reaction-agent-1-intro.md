### Provenance

Copied unchanged from NCTS `https://healthterminologies.gov.au/fhir/ValueSet/adverse-reaction-agent-1|1.1.1`. AUCDI Release 3 names this NCTS ValueSet for the element(s) below.

### Used by AUCDI Release 3

- Adverse reaction risk summary · Substance name (section 3.1.3, page 27)
- Adverse reaction risk summary · Adverse reaction event summary: Specific substance name (section 3.1.3, page 30)

### R3 text

**Adverse reaction risk summary · Substance name**

> Description: Identification of a specific substance, compounded product, combination therapy product, or class of substances that is considered to have a causal link to the adverse reaction.
> Code system/value set: The Adverse Reaction Agent value set published by the NCTS is recommended for binding to this data element. It currently includes all Substances (and classes) within SNOMED CT-AU and all AMT Product (notable) concepts.
> Examples: AMT provides concepts at various granularities from brand to specific substance:
> - TP: 3738011000036101|Amoxil|
> - TPUU: 4542011000036104|Amoxil Forte Sugar Free oral liquid|
> - MP: 27658006|Product containing amoxicillin|
> - MP: 831021000168104|measles + mumps + rubella live vaccine|
> - MPUU: 77502011000036108|amidotrizoate meglumine 66 g/100 mL + sodium amidotrizoate 10 g/100 mL solution|
> - MP: 785368006|Gadoteric acid-containing product|
> Note: The above examples reflect the AMT, v4.
> Specific substances and non-medicinal substances from SNOMED CT-AU:
> - 372687004|Amoxicillin|
> - 764147003|Cephalosporin|
> - 111088007|Latex|
> - 256259004|Pollen|
> - 762952008|Peanut|
> - 1222501000168103|Vegemite|
> - 348608005|Surgical adhesive tape|
> - 396014007|Barium sulfate|
> - 58281002|Gadolinium|
> - 426722004|Iodinated contrast media|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Use to record the substance implicated in the adverse reaction risk. For example:
>   - Where only class-level risk is known, record the class, such as penicillins, tree nuts, or insect venom.
>   - Where a specific substance is known, record it at the most precise level of detail available, such as amoxicillin, a proprietary amoxicillin product, peanuts, or bee venom.
> - Substances include but are not limited to:
>   - A therapeutic substance administered correctly at an appropriate dosage for the individual, including medications or vaccinations,
>   - Food,
>   - Material derived from plants or animals,
>   - Venom from insect stings and bites, or
>   - Physical objects commonly recorded as the proxy for a substance, such as Band-Aids or surgical tape.
>

**Adverse reaction risk summary · Adverse reaction event summary: Specific substance name**

> Description: Identification of the specific substance, that is considered to be the cause of this reaction event.
> Code system/value set: The Adverse Reaction Agent value set published by the NCTS is recommended for binding to this data element. It currently includes all Substances (and classes) within SNOMED CT-AU and all AMT Product (notable) concepts.
> Examples: Specific substances and non-medicinal substances from SNOMED CT-AU:
> - 372687004|Amoxicillin|
> - 764147003|Cephalosporin|
> - 412556009|Paracetamol + codeine|
> - 111088007|Latex|
> - 256259004|Pollen|
> - 762952008|Peanut|
> - 1222501000168103|Vegemite|
> - 348608005|Surgical adhesive tape|
> - 396014007|Barium sulfate|
> - 58281002|Gadolinium|
> - 426722004|Iodinated contrast media|
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Use to record a more detailed identification of the substance where this adds information beyond the previously identified ‘Substance name’. For example:
>   - a substance within a class, such as amoxicillin within penicillins or cashew within tree nuts;
>   - a proprietary product of a generic substance, such as a branded amoxicillin product; and
>   - a formulation or preparation of the substance, such as modified release, liquid, or topical forms.
> - Where the reaction event involves the same substance already identified in the parent ‘Substance name’ element, it is an implementation decision whether the substance name is intentionally duplicated within these reaction event details.
> - A substance includes, but is not limited to:
>   - therapeutic substances administered correctly and at an appropriate dosage for the individual, including a single-ingredient medicinal product, a compounded product, a combination therapy product, or a vaccination;
>   - food;
>   - material derived from plants or animals;
>   - venom from insect stings and bites; or
>   - physical objects commonly recorded as a proxy for a ‘substance’, such as Band-Aids or a specific brand of surgical tape.
>
