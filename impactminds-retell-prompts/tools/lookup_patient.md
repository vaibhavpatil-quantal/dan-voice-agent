# Tool: `lookup_patient`

- **type**: `custom`
- **url**: `https://n8n.srv1195750.hstgr.cloud/webhook/lookup-patient`
- **method**: `POST`
- **speak_during_execution**: `False`

## Description (LLM-facing)

Looks up an existing patient in the Impact Minds system using their first name, last name, and date of birth. You MUST extract all three values from the conversation before calling this function. Use this after the caller has confirmed they are an existing patient and has provided their full name and DOB.

The function searches GHL (the clinic's patient database) and returns either:
- found=true with the patient's contact ID, insurance on file, and tags (successful match)
- found=false with match_count=0 (no patient found)
- found=false with ambiguous=true (multiple possible matches — requires manual verification)

NEVER call this function with empty or partial arguments. Convert the caller's stated DOB into YYYY-MM-DD format before passing it. For example: if the caller says "December 21st 2000", pass dob="2000-12-21".

If the caller has not yet given their full name OR their DOB, do NOT call this function — ask the caller for the missing information first.

## Parameters schema

```json
{
  "additional_properties": false,
  "type": "object",
  "properties": {
    "first_name": {
      "type": "string",
      "description": "REQUIRED. The caller's first name as they stated it. Example: 'Sanjeev'. Never empty or null."
    },
    "last_name": {
      "type": "string",
      "description": "REQUIRED. The caller's last name as they stated it. Example: 'Yadav'. Never empty or null."
    },
    "dob": {
      "type": "string",
      "pattern": "^\\d{4}-\\d{2}-\\d{2}$",
      "description": "REQUIRED. The caller's date of birth in YYYY-MM-DD format. Example: if the caller says 'December 21st 2000', pass '2000-12-21'. Never empty, never null, never any other format."
    }
  },
  "required": [
    "first_name",
    "last_name",
    "dob"
  ]
}
```
