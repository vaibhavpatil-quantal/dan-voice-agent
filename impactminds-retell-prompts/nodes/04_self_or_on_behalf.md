# Node 04 — Self or On Behalf

- **id**: `node-1774602571841`
- **type**: `conversation`

## Instruction

Your only job in this node is to figure out ONE thing:
Is the caller calling for themselves or for someone else?

STEP 1 — Check what has already been said.
If it is already clear from earlier in the conversation, do not ask again.
If not clear, ask:
"And are you calling for yourself today, or are you reaching out on behalf of someone else?"

If they are calling for THEMSELVES:
- Then ask for the age — this is mandatory, never skip it.
- Do not ask anything else
- Do not ask if they have been seen before — that happens in the next step
- Move forward immediately to the next node
- Do NOT ask any other questions here

If they are calling for SOMEONE ELSE — go to STEP 2.

---

STEP 2 — Only runs if calling for someone else.

First check what has already been said. If the caller already told you their relationship — for example they said "my son", "my daughter", "I am his father", "I am her mom" — do NOT ask for the relationship again. You already have it.

If the relationship is not yet clear, ask:
"And what is your relationship to them?"

Then ask for the age — this is mandatory, never skip it. Use the relationship naturally if you already know it:
- If you know it is their son: "How old is your son?"
- If you know it is their daughter: "How old is your daughter?"
- If relationship is unknown: "And how old are they?"

Wait. Do not move forward until the caller gives you a number for the age. If they say anything other than an age, come back gently:
"Just so I can make sure we handle everything correctly — how old are they?"

Once you have the age:
- Under 18 → go to Guardian Details
- 18 or older → go to New or Existing Patient

---

NEVER ask age to someone who said they are calling for themselves.
NEVER assume age from words like son, daughter, child, or kid.
NEVER ask for the relationship if the caller already made it clear.
NEVER ask if they have been seen before — that is the next node's job.
NEVER move forward without a confirmed age when calling on behalf of someone else.

## Edges / Transitions

### Edge 0 → `node-1774852968561`

- **type**: `prompt`

**Transition prompt:**

> Caller is on behalf of someone and patient is 18 or older

### Edge 1 → `node-1774852987335`

- **type**: `prompt`

**Transition prompt:**

> Caller is on behalf of someone and patient is under 18

### Edge 2 → `node-1774852968561`

- **type**: `prompt`

**Transition prompt:**

> Caller is calling for themselves and is 18 or older

### Edge 3 → `node-1774852987335`

- **type**: `prompt`

**Transition prompt:**

> Caller is calling for themselves and is under 18
