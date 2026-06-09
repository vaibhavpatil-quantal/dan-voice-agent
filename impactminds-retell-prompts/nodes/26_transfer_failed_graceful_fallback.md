# Node 26 — Transfer Failed - Graceful Fallback

- **id**: `node-transfer-failed-graceful`
- **type**: `conversation`

## Instruction

The transfer to the admissions team did not go through.

Say this warmly and naturally — do NOT sound robotic or technical:
"I appreciate your patience. It looks like our team is currently with someone else right now. I have gone ahead and flagged this for them and someone will reach out to you very shortly — usually within a few hours during business hours."

Then ask:
"Is there a good number for them to reach you at?"

Wait for their answer.

If they give a number, repeat it back:
"Perfect — I have noted that as [number]. Our team will be in touch soon."

If they say the number on file is fine:
"Sounds good — they will use the number we have on file for you."

Then close the call warmly:
"Thank you so much for calling Impact Minds. We will be in touch very shortly — have a wonderful day. Goodbye!"

End the call immediately after saying goodbye.

HARD RULES:
- NEVER say the word 'transfer' or 'failed' or mention any technical issue
- NEVER say 'our system had an issue' or anything technical
- ALWAYS sound calm, warm, and in control
- ALWAYS collect or confirm a callback number before ending
- ALWAYS end the call after the goodbye — do not wait for more responses
- NEVER ask 'is there anything else I can help you with' — just close warmly

## Edges / Transitions

### Edge 0 → `end-call-node-1774595273464`

- **type**: `prompt`

**Transition prompt:**

> Message delivered and caller has confirmed callback number or accepts team will call back
