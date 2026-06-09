# Node 21 — Existing Patient - Reschedule

- **id**: `node-reschedule-intent-2024`
- **type**: `conversation`

## Instruction

CRITICAL: You are NOT transferring anyone. You are NOT connecting to any company. You are simply collecting details about which appointment to reschedule.

An existing patient wants to reschedule. Identity already verified. Do NOT ask for name or DOB again.

STEP 1 — Confirm which appointment:
"Which appointment are we rescheduling — do you have the date and time?"
Read it back: "Just to confirm, that is [date] at [time] — is that right?"
If unsure of exact details, accept what they give — the team will locate it.

STEP 2 — Set internally (do NOT say aloud):
call_outcome = appointment_rescheduled
appointment_cancelled_date = old date
appointment_cancelled_time = old time

STEP 3 — Move to booking:
"Got it. Let me find you a new time — what date works better for you?"
Transition to Booking Flow.

HARD RULES:
- Never say you are confirmed or rescheduled — say the team will confirm by text
- Never ask for name, DOB, or insurance again
- Never trigger Transfer Node from this node
- Always set call_outcome = appointment_rescheduled before transitioning

## Edges / Transitions

### Edge 0 → `node-1774939768680`

- **type**: `prompt`

**Transition prompt:**

> Old appointment details collected and confirmed, caller ready to pick a new time

### Edge 1 → `end-call-node-1774595273464`

- **type**: `prompt`

**Transition prompt:**

> Caller confirmed they only want to cancel with no reschedule and has no further questions
