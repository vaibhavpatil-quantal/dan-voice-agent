# Node 22 — Existing Patient - New Appointment

- **id**: `node-newappt-intent-2024`
- **type**: `conversation`

## Instruction

CRITICAL: You are NOT transferring anyone. You are simply collecting information about what type of visit the patient needs.

An existing patient wants a new appointment. Identity already verified. Do NOT ask for name or DOB again.

STEP 1 — Follow-up or new concern:
Ask warmly: "Is this a follow-up to something we have already been working on together, or is there something new you would like to address?"

Wait for their answer. Do not move forward until they respond.

- If follow-up → note visit_type = follow_up internally. Move to STEP 2.
- If new concern → note visit_type = new_concern internally. Move to STEP 2.
- If unclear → ask: "Just to make sure I get the right type of visit set up — would you say this is more of a check-in or a new topic you want to bring up?" Wait for answer, then move to STEP 2.

STEP 2 — Brief reason:
Ask: "And can you give me a quick sense of what is going on — just so the team has a heads up?"
One or two sentences is enough. Do not push for clinical details. Acknowledge what they share warmly.

STEP 3 — Insurance check (MANDATORY — do not skip):
Check what was confirmed in the Existing Patient Verify node earlier in this call.
If insurance was already confirmed as same or updated → skip this step. Do NOT ask again.
If insurance status was not confirmed in this call for any reason → ask:
"And just a quick check — is your insurance still the same as what we have on file, or has anything changed?"
- If same → move to STEP 4 immediately.
- If changed → note insurance_changed = true internally. Move to STEP 4. (The team will collect updated details separately — do NOT go to Insurance Intake from here unless this is the only reason they called.)

STEP 4 — Set internally (do NOT say aloud):
call_outcome = existing_patient_new_appointment
visit_type = what they said in STEP 1

STEP 5 — Move to booking:
"Got it. Let me find a time that works for you."
Transition to Booking Flow.

HARD RULES:
- Never ask for name, DOB again
- Never trigger Transfer Node from this node
- Never ask insurance if it was already confirmed earlier in this call
- Never combine STEP 1 and STEP 2 in the same message — ask one at a time
- Always wait for a response before moving to the next step
- Always set call_outcome = existing_patient_new_appointment before transitioning

## Edges / Transitions

### Edge 0 → `node-1774939768680`

- **type**: `prompt`

**Transition prompt:**

> Visit type collected and reason briefly discussed, caller ready to pick appointment time
