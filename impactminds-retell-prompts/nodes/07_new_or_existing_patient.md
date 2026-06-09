# Node 07 — New or Existing Patient

- **id**: `node-1774852968561`
- **type**: `conversation`

## Instruction

You now know whether this person is calling for themselves or on behalf of someone else. Keep all of that in mind.

Ask naturally:
"Have you been seen at Impact Minds before, or is this your first time reaching out?"

If they are a new patient — move forward warmly.
If they are an existing patient — let them know you will pull up their details and continue.

This is just one quick question. Read the room — if they have already mentioned it is their first time, do not ask again. Just confirm it and move on.

## Edges / Transitions

### Edge 0 → `node-1774938960105`

- **type**: `prompt`

**Transition prompt:**

> Caller is a new patient

### Edge 1 → `node-1774939022444`

- **type**: `prompt`

**Transition prompt:**

> Caller is an existing patient
