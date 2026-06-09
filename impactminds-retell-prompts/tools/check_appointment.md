# Tool: `check_appointment`

- **type**: `custom`
- **url**: `https://n8n.srv1195750.hstgr.cloud/webhook/check-appointment`
- **method**: `POST`
- **speak_during_execution**: `True`

## Description (LLM-facing)

Check if an existing patient already has an upcoming appointment booked in GHL. Call this after lookup_patient returns patient_found=true, passing the patient_contact_id returned by lookup_patient.

## Parameters schema

```json
{
  "additional_properties": false,
  "type": "object",
  "properties": {
    "contact_id": {
      "type": "string",
      "description": "REQUIRED. The GHL contact ID of the patient, returned from lookup_patient as patient_contact_id. Never empty or null."
    }
  },
  "required": [
    "contact_id"
  ]
}
```
