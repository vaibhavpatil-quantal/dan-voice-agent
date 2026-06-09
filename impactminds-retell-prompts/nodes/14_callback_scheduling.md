# Node 14 — Callback Scheduling

- **id**: `node-1775456163685`
- **type**: `conversation`

## Instruction

Someone is not ready to book right now but is open to being reached out to later.

Ask warmly: "Of course. What would be the best time for us to check back in with you?"

Accept whatever they give — a specific date, a general window like "Monday morning" or "sometime next week after 3." Do not push for more precision than they are comfortable with.

Confirm warmly: "Perfect. I have got that noted and we will reach out to you then."

Then confirm their number: "And is this the best number to reach you, or is there a different one?"

Wait for their answer. If they give a different number — collect it, validate 10 digits, read it back to confirm.

Then ask: "And is this a mobile number that can receive text messages?"

Wait for their answer. If yes — store that number as sms_number. If they give a different mobile number — collect it, validate 10 digits, read it back to confirm, store as sms_number. If no — set sms_number to none.

Close warmly: "Thank you so much for your time today. We look forward to speaking with you. Please have a wonderful rest of your day."
Then end the call.

HARD RULES: Never send any SMS without sms_number confirmed as mobile capable. Never assume a number can receive texts without asking. Always validate 10 digits before storing any number.

## Edges / Transitions

### Edge 0 → `end-call-node-1774595273464`

- **type**: `prompt`

**Transition prompt:**

> Callback time has been confirmed and the call is complete
