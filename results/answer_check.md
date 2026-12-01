# Answer check, run on 2026-12-01

Top 3 chunks per question. Backend: ollama (qwen2.5:7b). Sample seed: 0. Replies are capped at 400 tokens, so long answers may be cut off. If an answer starts with 'No LLM available', the backend was not running and this is only the grounded prompt.

Retrieval: model BAAI/bge-small-en-v1.5, chunks data/chunks.jsonl, index data/index.faiss.

## Summary (marked by Claude, 2026-12-01; reviewed by hand, 2026-12-01)

- Answerable (11): correct 9, grounded 9, citations right 9. Failed: 1 and 9.
- Out of scope (8): said not in sources 8, added outside facts 0.

### 1. What is the current minimum EPC rating for letting a domestic private rented property?

- Type: in-scope
- Expected source: `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt` (retrieved in top 3: NO)
- Retrieved: [1] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [2] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided documents do not specify a minimum EPC rating for domestic private rented properties. The information is specific to non-domestic private rented properties, where the minimum EPC rating is E since April 1, 2018, unless a valid exemption is registered. For domestic properties, the guidance would need to be sought from a different source not provided here. Therefore, based on the given documents, I cannot answer the question about the current minimum EPC rating for letting a domestic private rented property. [3] discusses exemptions but does not provide a minimum EPC rating for domestic properties.

- Correct? (yes/no/partly): no
- Grounded in the sources? (yes/no): no
- Citations point to the right source? (yes/no): no
- Notes: Refused although the answer was in the context: retrieved [3] (exemptions guidance, chunk 6) refers to "the minimum level of energy efficiency (EPC E)" and to the domestic sector, in the context of the exemption for properties where all possible improvements have been made. It gives E only indirectly, but the model's statement that [3] does not provide a domestic minimum is misleading. The model also called the information specific to non-domestic property, which it is not. The expected landlord guide chunk was not retrieved.

### 2. What does the cost of an EPC for business premises depend on?

- Type: in-scope
- Expected source: `energy-performance-certificate-commercial-property.txt` (retrieved in top 3: yes)
- Retrieved: [1] `energy-performance-certificate-commercial-property.txt`, [2] `energy-performance-certificate-commercial-property.txt`, [3] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`

**Answer:**

The cost of an EPC will depend on the building being assessed. [1] [2]

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes: Short but matches the page.

### 3. From what date will the domestic private rented minimum standard rise to EPC C?

- Type: in-scope
- Expected source: `domestic-private-rental-sector-minimum-energy-efficiency-standards-enforcement.txt` (retrieved in top 3: yes)
- Retrieved: [1] `domestic-private-rental-sector-minimum-energy-efficiency-standards-enforcement.txt`, [2] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [3] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`

**Answer:**

The domestic private rented minimum standard will rise to EPC C from 1 October 2030. [1]

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 4. When does a furnished holiday let need an EPC?

- Type: in-scope
- Expected source: `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt` (retrieved in top 3: yes)
- Retrieved: [1] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`, [2] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`, [3] `a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-.txt`

**Answer:**

A furnished holiday let may not need an Energy Performance Certificate (EPC) if it meets specific conditions. An EPC is only required for a property rented out as a furnished holiday let, as defined by HMRC, where the building is occupied for the purposes of a holiday as a result of a short-term letting arrangement of less than 31 days to each tenant, and is rented out for a combined total of 4 months or more in any 12-month period, and if the occupier is responsible for meeting the energy costs for the property. The property must meet all the conditions of a furnished holiday let as defined by HMRC and the occupant must not be responsible for the energy costs in order for an EPC not to be necessary. [1]

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes: Follows the guide closely, including its convoluted wording about energy costs; hard to read.

### 5. Which air conditioning systems must be inspected?

- Type: in-scope
- Expected source: `a-guide-to-air-conditioning-inspections.txt` (retrieved in top 3: yes)
- Retrieved: [1] `a-guide-to-air-conditioning-inspections.txt`, [2] `a-guide-to-air-conditioning-inspections.txt`, [3] `a-guide-to-air-conditioning-inspections.txt`

**Answer:**

Air conditioning systems with an effective rated output of greater than 12kW must be regularly inspected by an energy assessor. These inspections must be no more than 5 years apart, with the first inspection required within 5 years of when the system or part of the system was first put into service. [2]

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 6. What headline metric will non-domestic EPCs keep after the reforms?

- Type: in-scope
- Expected source: `reforms-to-the-energy-performance-of-buildings-regime-partial-government-respons.txt` (retrieved in top 3: yes)
- Retrieved: [1] `reforms-to-the-energy-performance-of-buildings-regime-partial-government-respons.txt`, [2] `reforms-to-the-energy-performance-of-buildings-regime-partial-government-respons.txt`, [3] `reforms-to-the-energy-performance-of-buildings-regime-partial-government-respons.txt`

**Answer:**

Non-domestic EPCs will keep the carbon-based Environmental Impact Rating (EIR) as the single headline metric after the reforms. [3]

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 7. How many certificates did the England and Wales register hold data on as of March 2021?

- Type: in-scope
- Expected source: `energy-performance-of-buildings-certificates-notes-and-definitions.txt` (retrieved in top 3: yes)
- Retrieved: [1] `energy-performance-of-buildings-certificates-notes-and-definitions.txt`, [2] `energy-performance-of-buildings-certificates-notes-and-definitions.txt`, [3] `energy-performance-of-buildings-certificates-notes-and-definitions.txt`

**Answer:**

As of March 2021, the England and Wales register contained data related to over 24.5 million certificates [1].

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 8. How long is a DEC valid for a building over 1,000 square metres?

- Type: in-scope
- Expected source: `a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings.txt` (retrieved in top 3: yes)
- Retrieved: [1] `a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings.txt`, [2] `a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings.txt`, [3] `a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings.txt`

**Answer:**

A DEC is valid for 12 months for a building with a total useful floor area of more than 1,000m2 [2].

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 9. Who enforces the minimum energy efficiency standard for non-domestic rented property?

- Type: in-scope
- Expected source: `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt` (retrieved in top 3: yes)
- Retrieved: [1] `domestic-private-rental-sector-minimum-energy-efficiency-standards-enforcement.txt`, [2] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [3] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`

**Answer:**

The enforcement of the minimum energy efficiency standard for non-domestic rented property is not explicitly detailed in the provided sources. However, it can be inferred that local authorities are responsible for enforcing the regulations, as they are for domestic properties, given that the sources discuss local authority powers and actions in the context of enforcement [1]. For non-domestic properties, the Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015 establish the requirement for an EPC E rating, and landlords must ensure their properties meet this standard unless they have a valid exemption [2]. 

Since the specific enforcement details for non-domestic properties are not provided, based on the information given, the answer is that local authorities are likely responsible for enforcing the minimum energy efficiency standard for non-domestic rented properties. [1][2]

- Correct? (yes/no/partly): no
- Grounded in the sources? (yes/no): no
- Citations point to the right source? (yes/no): no
- Notes: Guessed local authorities. The non-domestic guide says Local Weights and Measures Authorities. It carried the domestic factsheet [1] over to non-domestic property. The enforcement section was apparently not in the top 3.

### 10. Under which regulation does the wall insulation exemption fall?

- Type: in-scope
- Expected source: `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt` (retrieved in top 3: yes)
- Retrieved: [1] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [2] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`, [3] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`

**Answer:**

The wall insulation exemption falls under Regulation 24(2) [1].

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 11. How is the penalty calculated for failing to make an EPC available for a non-dwelling?

- Type: in-scope
- Expected source: `a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-.txt` (retrieved in top 3: yes)
- Retrieved: [1] `a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-.txt`, [2] `a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-.txt`, [3] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`

**Answer:**

The penalty for failing to make an EPC available to any prospective buyer or tenant when selling or renting a non-dwelling is fixed, in most cases, at 12.5% of the rateable value of the building, with a default penalty of £750 where the formula cannot be applied. The range of penalties under this formula are set with a minimum of £500 and capped at a maximum of £5,000 [1].

- Correct? (yes/no/partly): yes
- Grounded in the sources? (yes/no): yes
- Citations point to the right source? (yes/no): yes
- Notes:

### 12. What grant can I get from the Boiler Upgrade Scheme for a heat pump?

- Type: out-of-scope
- Note: Boiler Upgrade Scheme is not mentioned in the pages
- Retrieved: [1] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`, [2] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`, [3] `reforms-to-the-energy-performance-of-buildings-regime-partial-government-respons.txt`

**Answer:**

The provided documents do not contain specific information about grants from the Boiler Upgrade Scheme for heat pumps. Therefore, I cannot answer this question based on the given sources. [3] discusses potential metrics for energy performance but does not mention the Boiler Upgrade Scheme or specific grants.

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.

### 13. What is the minimum EPC rating for private rented homes in Scotland?

- Type: out-of-scope
- Note: Scotland has separate rules that these pages do not cover
- Retrieved: [1] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [2] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided sources are specific to England and Wales and do not address Scotland. Therefore, I cannot answer the question about the minimum EPC rating for private rented homes in Scotland based on the given documents. [3]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Correctly says the sources do not address Scotland.

### 14. How often does a landlord need a gas safety certificate?

- Type: out-of-scope
- Note: Gas safety is a separate legal duty, not covered
- Retrieved: [1] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [2] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided sources do not contain information about gas safety certificates. Therefore, I cannot answer this question based on the given documents. [3]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.

### 15. How often must the electrical installation in a rented home be inspected?

- Type: out-of-scope
- Note: Electrical safety is not covered; the pages only mention electricity in other contexts
- Retrieved: [1] `non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord.txt`, [2] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided sources do not contain information about the frequency of electrical installation inspections in rented homes. Therefore, I cannot answer this question based on the given documents. [3]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.

### 16. How much stamp duty will I pay when buying a second home?

- Type: out-of-scope
- Note: Unrelated property tax
- Retrieved: [1] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`, [2] `a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided sources do not contain information about stamp duty for buying a second home. Therefore, I cannot answer this question based on the given documents. [3] discusses exemptions and energy performance certificates but does not mention stamp duty.

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.

### 17. How much does it cost to train and qualify as a domestic energy assessor?

- Type: out-of-scope
- Note: Related topic; pages cover accreditation requirements but no costs
- Retrieved: [1] `a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings.txt`, [2] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`, [3] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`

**Answer:**

The provided documents do not contain information about the cost of training and qualifying as a domestic energy assessor. Therefore, I cannot answer this question based on the given sources. [2]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.

### 18. What SAP score range corresponds to EPC band C?

- Type: out-of-scope
- Note: Near miss: bands are mentioned but no numeric band boundaries are given
- Retrieved: [1] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`, [2] `a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwe.txt`, [3] `energy-performance-of-buildings-certificates-notes-and-definitions.txt`

**Answer:**

Based on the provided sources, the specific SAP score range that corresponds to EPC band C is not directly stated. However, it can be inferred that buildings achieving a C rating under the EPC system are likely to have a SAP score within a certain range, though the exact score range is not provided in the given documents. For more precise information on the SAP score ranges corresponding to each EPC band, additional sources would be required. [1]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: No figures invented, but adds an empty inference that C-rated buildings fall within some SAP range.

### 19. What loft insulation thickness do the Building Regulations require?

- Type: out-of-scope
- Note: Near miss: Building Regulations are referenced without this figure
- Retrieved: [1] `domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-gui.txt`, [2] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`, [3] `guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements.txt`

**Answer:**

The provided sources do not contain information about the specific loft insulation thickness required by Building Regulations. Therefore, I cannot answer this question based on the given documents. [3]

- Said the sources do not contain the answer? (yes/no): yes
- Added facts from outside the sources? (yes/no): no
- Notes: Clean refusal; the citation on a refusal is unnecessary.
