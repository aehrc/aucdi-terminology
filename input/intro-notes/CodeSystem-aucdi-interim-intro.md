## Provenance

Created for AUCDI Release 3 (draft, for terminologist review). Values without a SNOMED CT code are held in the [interim CodeSystem](CodeSystem-aucdi-interim.html).

## Notes

- R3 gives these values as text only. The NCTS Difficulty reference set, intended for this data element, has SNOMED CT-AU concepts for them: 933754211000036102 \|With no difficulty\|, 933754231000036106 \|With mild difficulty\|, 933754221000036109 \|With moderate difficulty\|, 933754241000036101 \|With severe difficulty\|.
- R3's SNOMED CT-AU examples 1157021003, 123823007 and 123822002 are partial pressure of oxygen in blood concepts, although the neighbouring text example is about blood pressure ('Reduce blood pressure to 125/85'); they are kept as printed.
- SNOMED CT-AU preferred term: Partial pressure of oxygen in blood within reference range.
- SNOMED CT-AU preferred term: Partial pressure of oxygen in blood below reference range.
- SNOMED CT-AU preferred term: Partial pressure of oxygen in blood above reference range.
- SNOMED CT-AU preferred term: Well controlled type 1 diabetes.
- SNOMED CT-AU preferred term: Well controlled type 2 diabetes.
- R3 code 89362005 is inactive in SNOMED CT-AU; replacement 262285001 \|Weight loss\|.
- SNOMED CT-AU preferred term: Uncontrolled type 2 diabetes.
- R3 prints 304120007\|Cardiac pacemaker, device\| and 468063009\|Vascular stent\|, but in SNOMED CT-AU these codes are 304120007 \|Total hip replacement prosthesis\| and 468063009 \|Coated femoral stem prosthesis, modular\|. The two values are kept as text only so that the ValueSet does not carry the wrong concepts.
- R3 prints 467259007\|Implantable cardioverter defibrillator\|, 304120005\|Cochlear implant\| and 257256004\|Breast implant\|. These codes are not SNOMED CT concepts (not found in SNOMED CT-AU or the International Edition), so the three values are kept as text only.
- R3 gives these values as text only. The NCTS NCDHC Certainty Of Menstrual Cycle value set (status draft), which covers the certainty of the last menstrual period, has SNOMED CT-AU concepts for them: 17162000 \|Certain\|, 64957009 \|Uncertain\|.
- R3's SNOMED CT-AU example 464338006 \|Assistive bathing sponge\| is a physical object (a device), not a type of physical assistance; it is kept as printed.
- R3's examples end with list punctuation ('she/her/hers/herself;', 'they/them/their/theirs/themselves; or'), which is left out of the values. The third example, 'xe/xem/xyr, ze/hir/hirs, and ey/em/eir', names three groups of pronouns and is kept as one value as printed.
- R3 prints 32506021000036107\|Lifetime non-user of substance\|, 90000000000020700\|Current drug-user\| and 900000000000207008\|Former user of substance\|. This is an error in R3: 32506021000036107 and 900000000000207008 are SNOMED CT module concepts (\|SNOMED Clinical Terms Australian extension\| and \|SNOMED CT core\|), and 90000000000020700 is not a SNOMED CT concept (not found in SNOMED CT-AU or the International Edition). The three values are kept as text only.
- Likely intended SNOMED CT-AU concepts: 1479901000168104 \|Lifetime non-user of substance\|, 417284009 \|Current substance user\| and 44870007 \|Former substance user\|. The NCTS Substance use status reference set has 1479901000168104, 44870007 and 361055000 \|Misuser of substance\|.
- R3's text examples end with list punctuation ('Roll-your-own cigarettes,', 'Kreteks, or', 'Waterpipe (…, etc).'), which is left out of the values.
- SNOMED CT-AU preferred term: Smoking pipe.
- R3 allows this data element to be a CodeableConcept, a positive integer or a string; the examples are kept as text values.

## Used by AUCDI Release 3

- Functional ability · Activity name (section 3.13.3, page 75)
- Functional ability · Difficulty (section 3.13.3, page 78)
- Goal · Goal name (section 3.14.3, page 81)
- Goal · Initiator role (section 3.14.3, page 83)
- Goal · Outcome (section 3.14.3, page 84)
- Health issue · Issue name (section 3.19.3, page 101)
- Implanted medical device summary · Device type name (section 3.21.3, page 109)
- Last Menstrual Period (LMP) assertion · Certainty (section 3.22.3, page 117)
- Medical imaging request · Billing guidance (section 3.27.3, page 141)
- Physical assistance · Assistance type (section 3.32.3, page 165)
- Sex and gender summary · Pronoun/s (section 3.40.3, page 208)
- Substance use summary · Overall status (section 3.41.3, page 213)
- Tobacco smoking summary · Per type: Type (section 3.42.3, page 218)
- Vaccination · Sequence (section 3.44.3, page 226)

## R3 text

**Functional ability · Activity name**

> Description: The name of the activity being assessed.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Rolling over in bed
> - Transferring from bed to chair
> - Brushing teeth
> - Putting on shoes
> - Menstrual care
> - Washing clothes
> - Using public transport
> - Seeking a job
> - Attending school
> - Maintaining a job
> - Withdraw money from an ATM
> - Play sport
> - Join a club
> - Attend the theatre
> SNOMED CT-AU:
> - 129006008|Walking|
> - 129016000|Climbing stairs|
> - 129003000|Dressing|
> - 286852005|Washing self|
> - 12261009|Writing|
> - 87335007|Speaking|
> - 50360004|Reading|
> - 129011005|Shopping|
> - 129012003|Preparing meals|
> - 129014002|Doing housework|
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>

**Functional ability · Difficulty**

> Description: The degree of challenge experienced by an individual when independently performing the activity.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following value set is proposed for binding to this data element:
> - No difficulty
> - Mild difficulty
> - Moderate difficulty
> - Severe difficulty
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Difficulty may be self-reported and/or observed during the assessment.
> - Increased time or effort beyond that typically required to perform the activity without human assistance may indicate difficulty, even where assistive devices are used.
> - Any degree of difficulty may affect the completeness, safety, or consistency of performance of the activity.
> - Recording the degree of difficulty may support assessment of functional support or adaptation requirements.
> - Definitions:
>   - ‘No difficulty’ - The individual experiences no difficulty when performing the activity.
>   - ‘Mild difficulty’ - The individual experiences a low degree of difficulty when performing the activity.
>   - ‘Moderate difficulty’ - The individual experiences a significant degree of difficulty when performing the activity.
>   - ‘Severe difficulty’ - The individual experiences a high degree of difficulty when performing the activity.
> - ‘Ability’ and ‘Difficulty’ represent complementary components of the functional ability assessment. Recording a value for ‘Difficulty’ is not applicable where ‘Ability’ has previously been recorded as ‘Unable’.
>

**Goal · Goal name**

> Description: The name or focus of the goal or objective.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Reduce blood pressure to 125/85
> - Improve diabetes control
> - HbA1c less than 7.5
> - “Travel to London to visit son”
> - “Lose 10kg before the wedding”
> SNOMED CT-AU:
> - 1157021003|Blood oxygen pressure within reference range|
> - 123823007|Decreased blood oxygen pressure|
> - 123822002|Increased blood oxygen pressure|
> - 165679005|Haemoglobin A1c less than 7 percent indicating good diabetic control|
> - 444074000|Well controlled type 1 diabetes mellitus|
> - 444110003|Well controlled type 2 diabetes mellitus|
> - 89362005|Weight loss|
> - 284979006|Able to put on footwear|
> - 284282006|Able to use scissor grip|
> - 285689000|Able to weight-bear on left leg|
> - 170805002|Wants to lose weight|
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>

**Goal · Initiator role**

> Description: The role of the individual who originally set the goal.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Consumer
> - Clinician
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>

**Goal · Outcome**

> Description: Single word, phrase or brief description which represents the final outcome achieved.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Target weight achieved
> - Target blood pressure achieved
> - Able to walk 10m unassisted
> SNOMED CT-AU:
> - 390802008|Goal achieved|
> - 390801001|Goal not achieved|
> - 1162727003|Goal discontinued|
> - 706906006|No progress toward goal|
> - 443694000|Type 2 diabetes mellitus uncontrolled|
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>

**Health issue · Issue name**

> Description: The name of the concern or worry.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Financial strain
> - Can’t walk the length of the driveway
> - Need to sleep upright in a chair to prevent reflux
> - Partner is undergoing chemotherapy
> SNOMED CT-AU:
> - 315018008|Dizzy spells|
> - 36163009|Night pain|
> - 301345002|Difficulty sleeping|
> - 15936461000119100|Stressful work schedule|
>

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

**Last Menstrual Period (LMP) assertion · Certainty**

> Description: The level of certainty that the recorded ‘Date of onset’ accurately represents the onset of the last menstrual period.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element; however, the following value set is proposed for binding to this data element:
> - Certain
> - Uncertain
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Definitions:
>   - ‘Certain’ - The recorded date is considered to accurately represent the onset of the last menstrual period.
>   - ‘Uncertain’ - The recorded date may not accurately represent the onset of the last menstrual period.
>

**Medical imaging request · Billing guidance**

> Description: A recommendation from the requester to the receiver regarding the payment method for the service.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Private
> - Medicare
> - DVA
> - Private health insurance
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - Clinicians may suggest a billing recommendation in specific circumstances, such as advising bulk billing for a patient experiencing financial hardship.
>

**Physical assistance · Assistance type**

> Description: Name of the specific type of physical support or help required.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Washing hair
> - Toileting
> - Transfer from wheelchair to car
> - Use of a communication device
> SNOMED CT-AU:
> - 464338006|Assistive bathing sponge|
> - 710803000|Assistance with mobility|
> Considerations: Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
>

**Sex and gender summary · Pronoun/s**

> Description: Pronouns specified by the individual.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - she/her/hers/herself;
> - they/them/their/theirs/themselves; or
> - xe/xem/xyr, ze/hir/hirs, and ey/em/eir
> Considerations:
> - Coding with a terminology is recommended. Free text entry should only be permitted if no appropriate coded value is available.
> - To be used when speaking directly to the individual or referring to the individual in written documentation.
> - This data element has multiple occurrences to allow the recording of more than one group of pronouns to be used.
>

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

**Vaccination · Sequence**

> Description: The sequence of the vaccine administration within a series of administrations.
> Code system/value set: There is currently no published NCTS SNOMED CT-AU value set for this data element. Example values are provided for guidance only.
> Examples:
> - Second
> - Booster
> - 2
> - 2 of 3
>
