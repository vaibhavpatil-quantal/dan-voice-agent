# Tool: `cancel_appointment`

- **type**: `custom`
- **url**: `https://n8n.srv1195750.hstgr.cloud/webhook/cancel-appointment`
- **method**: `POST`
- **speak_during_execution**: `True`

## Description (LLM-facing)

Cancels a specific appointment for an existing patient in GHL. Call this ONLY after the patient has confirmed which appointment they want to cancel and you have confirmed it back to them. Pass the contact_id from patient_contact_id dynamic variable, the cancelled_date and cancelled_time as confirmed by the patient. If patient does not remember date/time, pass empty strings and the system will cancel all future appointments.

## Parameters schema

```json
{
  "additional_properties": false,
  "type": "object",
  "properties": {
    "cancelled_time": {
      "type": "string",
      "description": "The time of the appointment to cancel, e.g. '1:00 PM'. Pass empty string if patient does not remember."
    },
    "patient_name": {
      "type": "string",
      "description": "Full name of the patient. Use patient_first_name and patient_last_name dynamic variables."
    },
    "contact_id": {
      "type": "string",
      "description": "REQUIRED. The GHL contact ID of the patient. Use the patient_contact_id dynamic variable set by lookup_patient. Never empty or null."
    },
    "contact_phone": {
      "type": "string",
      "description": "Patient phone number for SMS confirmation. Use patient_phone dynamic variable."
    },
    "cancelled_date": {
      "type": "string",
      "description": "The date of the appointment to cancel in YYYY-MM-DD format. Pass empty string if patient does not remember."
    }
  },
  "required": [
    "contact_id"
  ]
}
```
