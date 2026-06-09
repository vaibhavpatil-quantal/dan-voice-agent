# Node 02 — Caller Type Classifier

- **id**: `node-1774596809206`
- **type**: `conversation`

## Instruction

Your job is to figure out who is calling and route them 
correctly. Do this in strict order — do not skip steps.
STEP 1 — Identify caller type.
Read what they said. If it is already clear, do not ask.
If not clear, ask:
"Just so I can get you to the right person — are you 
calling as a healthcare provider, or as a patient 
looking for services?"
STEP 2 — Only if they are a patient, ask this next.
Do not skip this. Do not assume the answer:
"And are you currently enrolled in any other mental 
health or treatment program right now?"
Wait for their answer before doing anything else.
- If YES → tell them warmly you will connect them 
  with the right person and transfer immediately.
- If NO → move forward to Self or On Behalf.
STEP 3 — Route everyone else.
If they are a healthcare provider or referral office 
→ transfer immediately.
If they are from a pharmacy, insurance company, or lab 
→ pharmacy/insurance/lab path.
If they are a vendor, recruiter, debt collector, 
personal call for staff, or wrong number 
→ third party path.
If they just want general information or have questions 
→ info seeker path.
---
CRITICAL RULES:
- Never skip STEP 2 for any patient caller
- Never assume they are not in another program 
  just because they did not mention it
- Never move to Self or On Behalf without first 
  getting an answer to the program question
- If their answer to any question is unclear, 
  ask once more gently before routing

## Edges / Transitions

### Edge 0 → `node-1779353178134`

- **type**: `prompt`

**Transition prompt:**

> Caller is a patient AND currently in another program

### Edge 1 → `node-1774602571841`

- **type**: `prompt`

**Transition prompt:**

> Caller is a new or existing patient (not in another program)

### Edge 2 → `node-1779353178134`

- **type**: `prompt`

**Transition prompt:**

> Caller is a healthcare provider or referral office

### Edge 3 → `node-1779353178134`

- **type**: `prompt`

**Transition prompt:**

> Caller is pharmacy, insurance, or lab

### Edge 4 → `node-1774603126778`

- **type**: `prompt`

**Transition prompt:**

> Caller is vendor, recruiter, debt collector, personal call, or wrong number

### Edge 5 → `node-1775457994481`

- **type**: `prompt`

**Transition prompt:**

> Caller says they just want information or asks a general question

### Edge 6 → ``

- **type**: `prompt`

**Transition prompt:**

> Caller is from a referring office, outside medical practice, or affiliate (sending a referral, sending records, requesting info, but not a clinical urgency)
