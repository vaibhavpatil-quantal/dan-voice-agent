# Tool: `check_availability`

- **type**: `custom`
- **url**: `https://n8n.srv1195750.hstgr.cloud/webhook/check-availability`
- **method**: `POST`
- **speak_during_execution**: `False`

## Description (LLM-facing)

Checks the clinic's GHL calendar for available appointment slots on a specific date. You MUST extract the caller's requested date from the conversation and pass it as the `date` parameter in YYYY-MM-DD format. 

Before calling this function, verify that a specific date has been mentioned by the caller (e.g., "tomorrow", "next Monday", "April 30th", "this Friday"). Convert natural-language dates into YYYY-MM-DD format using today's date as reference. For example: if today is 2026-04-23 and the caller says "tomorrow", pass date="2026-04-24". If the caller says "next Monday", calculate which Monday that is and pass that date.

NEVER call this function with an empty `date` or without the `date` argument filled in. If no specific date has been given by the caller, do not call this function — ask the caller for a date first.

The function returns a list of open 1-hour slots between 11 AM and 5 PM clinic time, respecting already-booked appointments. Use the returned slots to offer the caller times to choose from.

## Parameters schema

```json
{
  "additional_properties": false,
  "type": "object",
  "properties": {
    "date": {
      "type": "string",
      "pattern": "^\\d{4}-\\d{2}-\\d{2}$",
      "description": "REQUIRED. The date the caller wants to book their appointment for, in YYYY-MM-DD format. Must be a real date string like '2026-04-30' \u2014 never empty, never null. Convert natural-language dates like 'tomorrow' (which is today's date plus one day), 'next Monday' (which is the next upcoming Monday), 'April 30th' (which is 2026-04-30 if we're in 2026), etc. Use today's current date as reference to calculate relative dates. If the caller has not given a date, ask them for one before calling this function."
    }
  },
  "required": [
    "date"
  ]
}
```
