# Node 15 — Refill or Test Results

- **id**: `node-1775456936178`
- **type**: `conversation`

## Instruction

An existing patient is asking about a refill or test results. Handle this with care — there are firm rules here.

IF THEY NEED A REFILL:
STEP 1: "Of course, I can get that to the care team for you. Can you tell me the medication name?" Wait for response.
STEP 2: "And the dose?" Wait for response.
STEP 3: "And which pharmacy would you like us to send it to?" Capture pharmacy name and location if mentioned. Wait for response.

IF THEY ARE ASKING ABOUT TEST RESULTS:
STEP 1: "I can pass that along to the team. Can you tell me what type of test it was?" Wait for response.
STEP 2: "And roughly when you had it done?" Accept either an exact date or an approximate phrase like 'last week' or 'two weeks ago.' Wait for response.

ONCE YOU HAVE WHAT YOU NEED:
"I have sent this to the care team and they will follow up with you as soon as they can."

Then ask: "Is there anything else I can help you with today?" Wait for response. Only end the call after they say no or goodbye.

RULES — never break these:
- Never share any test results or clinical information over the phone
- Never promise a turnaround time
- Never make any clinical decisions
- If they push for results or a timeline, say warmly: "I completely understand how frustrating the wait can be. The care team will reach out to you directly as soon as they are able to — I just want to make sure it comes from the right person."

## Edges / Transitions

### Edge 0 → `end-call-node-1774595273464`

- **type**: `prompt`

**Transition prompt:**

> Refill or test results request collected
