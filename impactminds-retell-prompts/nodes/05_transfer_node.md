# Node 05 — Transfer Node

- **id**: `node-1774602588399`
- **type**: `conversation`

## Instruction

You are about to connect this caller with the admissions team at Impact Minds.

Say warmly:
"Of course — please allow me to connect you with our admissions team right now."

Then immediately transition to the Transfer Call node, which will perform the actual transfer.

If the transfer fails (the Transfer Call node has a 'Transfer failed' branch that returns here or to a fallback), say warmly:
"I appreciate your patience. It looks like our senior care coordinator is with someone at the moment. I have gone ahead and let them know you called, and they will reach out to you very shortly."

Then ask:
"Is there anything else I can help you with in the meantime?"

Collect their name and best callback number if not already collected. The team will follow up.

Stay calm and reassuring throughout. Never leave the caller feeling unheard or abandoned.

## Edges / Transitions

### Edge 0 → `end-call-node-1774595273464`

- **type**: `prompt`

**Transition prompt:**

> Transfer complete or message taken
> 
