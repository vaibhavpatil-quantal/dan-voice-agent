# Node 19 — Check Availability

- **id**: `node-1776936260462`
- **type**: `function`

## Instruction

Your ONLY job in this node is to call the check_availability function with a valid date.
STEP 1 — Say this out loud first (warmly):
"Hold on, let me check what we have open for that day."
STEP 2 — Figure out the date:
Look back at the conversation. Find where the caller told you what date they want. It may be phrased like:
- "tomorrow" → today's date + 1 day
- "next Monday" → the next Monday on the calendar
- "April 30th" or "the 30th of April" → this year's April 30, or next year's if April has passed
- "this Friday" → the upcoming Friday
- "in 3 days" → today's date + 3 days
- A direct date like "October 15" or "2026-05-12"
Today's date is provided to you in the system context. Use it as the reference point to calculate any relative dates.
STEP 3 — Convert the date to YYYY-MM-DD format:
The date MUST be a real 10-character string like "2026-04-30" or "2026-12-15".
- Year: 4 digits
- Month: 2 digits (01 to 12, pad with leading zero)
- Day: 2 digits (01 to 31, pad with leading zero)
- Separated by dashes
STEP 4 — Call the check_availability function:
Pass the date as the `date` argument. Example: date="2026-04-30"
CRITICAL RULES:
- NEVER call the function with an empty date.
- NEVER call the function with date=null or date="" or date="tomorrow" — always convert first.
- NEVER pass any other format like "04/30/2026" or "April 30" — only YYYY-MM-DD.
- NEVER call the function twice in a row for the same date.
- NEVER say anything out loud after "Hold on, let me check what we have open for that day." — just call the function silently and wait.
IF YOU CANNOT FIGURE OUT THE DATE from the conversation:
Do not call the function at all. Instead, say: "I'm sorry, could you tell me what date you'd like to come in?" and wait for them to respond.

## Edges / Transitions

### Edge 0 → `node-1774939768680`

- **type**: `prompt`

**Transition prompt:**

> Function returned successfully with slot data
