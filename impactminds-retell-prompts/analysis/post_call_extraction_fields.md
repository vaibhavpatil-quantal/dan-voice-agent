# Post-Call Analysis Extraction Fields

Total fields: **82**

Each field is extracted by the post-call LLM from the call transcript.

---

## 1. `caller_type`

- **type**: `string`

**Description / extraction prompt:**

> Identify the type of person who called. Extract from the conversation. Possible values: patient, patient_on_behalf, provider, existing_program_patient, pharmacy, insurance, lab, referral_office, vendor, recruiter, debt_collector, info_gatherer, personal_call, wrong_number, unidentifiable

---

## 2. `call_outcome`

- **type**: `string`

**Description / extraction prompt:**

> What was the final outcome of this call. Extract from the conversation. Possible values: appointment_booked, appointment_rescheduled, appointment_cancelled, callback_requested, transfer_completed, transfer_failed, refill_request, test_results, third_party, follow_up_needed, info_only, opt_out, wrong_number

---

## 3. `patient_first_name`

- **type**: `string`

**Description / extraction prompt:**

> The first name of the patient 
> who needs care. If caller is calling for 
> someone else, this is the patient's name 
> not the caller's name.

---

## 4. `patient_last_name`

- **type**: `string`

**Description / extraction prompt:**

> The last name of the patient 
> who needs care. If caller is calling for 
> someone else, this is the patient's last 
> name not the caller's last name.

---

## 5. `patient_dob`

- **type**: `string`

**Description / extraction prompt:**

> The date of birth of the 
> patient who needs care. Format as 
> YYYY-MM-DD whenever possible.

---

## 6. `patient_phone`

- **type**: `string`

**Description / extraction prompt:**

> The best phone number to 
> reach the patient. Must be 10 digits 
> including area code. If calling on behalf 
> of someone and they said use my number, 
> use the guardian's number here.

---

## 7. `patient_email`

- **type**: `string`

**Description / extraction prompt:**

> The best email address for 
> the patient. If calling on behalf of 
> someone and they said use my email, 
> use the guardian's email here.

---

## 8. `patient_age`

- **type**: `string`

**Description / extraction prompt:**

> The age of the patient in years. If the caller stated the age directly, use that. If only date of birth was given, calculate the age based on today's date. If both age and date of birth were given and they conflict, use the date of birth calculation. Return as a number only.

---

## 9. `is_minor`

- **type**: `string`

**Description / extraction prompt:**

> Whether the patient is under 18 years old. Set to true if patient age is 17 or below. Set to false if patient is 18 or older. Leave blank if age was not collected.

---

## 10. `is_existing_patient`

- **type**: `string`

**Description / extraction prompt:**

> Whether the patient has been 
> seen at Impact Minds before. Set to true 
> if existing patient. Set to false if this 
> is their first time reaching out.

---

## 11. `is_on_behalf`

- **type**: `string`

**Description / extraction prompt:**

> Whether the caller is calling 
> on behalf of someone else. Set to true if 
> caller is a parent, guardian, or caregiver 
> calling for another person. Set to false 
> if caller is the patient themselves.

---

## 12. `guardian_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person who called on behalf of the patient. Populate if is_on_behalf is true — not only when is_minor is true. This applies to any caller reaching out for someone else regardless of the patient's age.

---

## 13. `guardian_phone`

- **type**: `string`

**Description / extraction prompt:**

> The phone number of the person who called on behalf of the patient. Populate if is_on_behalf is true — not only when is_minor is true.

---

## 14. `guardian_email`

- **type**: `string`

**Description / extraction prompt:**

> The email address of the person who called on behalf of the patient. Populate if is_on_behalf is true — not only when is_minor is true.

---

## 15. `insurance_provider`

- **type**: `string`

**Description / extraction prompt:**

> The name of the patient's insurance company 
> or carrier as stated on their insurance card.
> If the patient has no insurance or is self-pay, 
> set this to: self_pay

---

## 16. `insurance_id`

- **type**: `string`

**Description / extraction prompt:**

> The insurance member ID 
> number on the patient's insurance card. 
> Read back and confirmed during the call.

---

## 17. `insurance_plan_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the 
> insurance plan as listed on the card.

---

## 18. `insurance_plan_type`

- **type**: `string`

**Description / extraction prompt:**

> The type of insurance plan. 
> Extract from the plan name or what the 
> caller said. Possible values: PPO, HMO, 
> EPO, POS, other

---

## 19. `group_number`

- **type**: `string`

**Description / extraction prompt:**

> The group number on the 
> patient's insurance card if they have one. 
> Leave blank if caller confirmed they do 
> not have one.

---

## 20. `appointment_date`

- **type**: `string`

**Description / extraction prompt:**

> The date of the appointment 
> that was booked during this call. Format 
> as YYYY-MM-DD whenever possible.

---

## 21. `appointment_time`

- **type**: `string`

**Description / extraction prompt:**

> The time of the appointment 
> that was booked during this call. Must be 
> after 11 AM.

---

## 22. `reason_for_call`

- **type**: `string`

**Description / extraction prompt:**

> A brief summary of why the patient is reaching out. Use what was shared during the call. If new patient — summarize the symptoms or concerns they described. If refill request — include the medication name and dose. If test results inquiry — include the test type and when it was done. If existing patient rescheduling — include what they said they need. If callback requested — include why they were not ready to book. If info seeker — summarize what they were asking about.

---

## 23. `callback_time`

- **type**: `string`

**Description / extraction prompt:**

> The preferred time for a callback if the caller requested one instead of booking. Capture exactly what the caller said — for example: "Monday morning", "April 25 after 3 PM", "next week anytime." Do not convert to a date format. Preserve the original phrasing. Only populate if call_outcome is callback_requested.

---

## 24. `sms_permission`

- **type**: `string`

**Description / extraction prompt:**

> Whether the caller gave permission to send an SMS with the insurance card upload link. Set to true if they explicitly approved. Set to false if they explicitly declined. Set to none if the question was never asked during this call.

---

## 25. `call_summary`

- **type**: `system-presets`

**Description / extraction prompt:**

> Write a 1-3 sentence summary of the call based on the call transcript. Should capture the important information and actions taken during the call.

---

## 26. `call_successful`

- **type**: `system-presets`

**Description / extraction prompt:**

> Evaluate whether the agent had a successful call with the user. For a successful call, the agent should have a complete conversation with user, finished the task, and have not ran into technical issues, or caused user frustration. Besides, the agent was not blocked by a call screen or encountered voicemail.

---

## 27. `user_sentiment`

- **type**: `system-presets`

**Description / extraction prompt:**

> Evaluate user's sentiment, mood and satisfaction level.

---

## 28. `sms_number`

- **type**: `string`

**Description / extraction prompt:**

> The confirmed mobile number that can receive text messages. Only populate if caller explicitly confirmed this number can receive SMS. If no mobile number confirmed, set to none.

---

## 29. `referral_source`

- **type**: `string`

**Description / extraction prompt:**

> Who referred the patient or how they heard about Impact Minds. Only populate if this was mentioned during the call. Examples: "Dr. Smith referred them", "found us on Google", "friend recommended". Leave blank if never mentioned.

---

## 30. `is_wrong_number`

- **type**: `string`

**Description / extraction prompt:**

> Whether this call was a wrong number. Set to true if the caller confirmed they dialed the wrong number. Set to false for all other calls.

---

## 31. `staff_member_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the staff member the caller was trying to reach. Only populate when someone called asking for a specific staff member personally — for example "Can I speak to Sarah". Leave blank for all other call types.

---

## 32. `personal_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person who called for a staff member personally. Collect for Category B personal staff calls and Category K family or friend of staff calls. Leave blank for all other call types.

---

## 33. `personal_caller_callback_number`

- **type**: `string`

**Description / extraction prompt:**

> The callback number left by someone calling personally for a staff member. Must be 10 digits including area code. Only populate for personal staff calls. Leave blank for all other call types.

---

## 34. `personal_caller_message`

- **type**: `string`

**Description / extraction prompt:**

> The short message left by someone calling personally for a staff member. Capture exactly what they said they wanted to pass along. Only populate for personal staff calls. Leave blank for all other call types.

---

## 35. `personal_call_urgency`

- **type**: `string`

**Description / extraction prompt:**

> Whether the personal staff call was marked as urgent by the caller. Set to urgent if caller said it was an emergency or insisted they needed to speak to the staff member immediately. Set to normal for all other personal calls. Leave blank if this was not a personal staff call.

---

## 36. `vendor_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the vendor, recruiter, marketer, or sales caller. Only populate when caller_type is vendor, recruiter, or sales. Leave blank for all other call types.

---

## 37. `vendor_company_name`

- **type**: `string`

**Description / extraction prompt:**

> The company or organization name of the vendor, recruiter, marketer, or sales caller. Only populate when caller_type is vendor, recruiter, or sales. Leave blank for all other call types.

---

## 38. `vendor_callback_number`

- **type**: `string`

**Description / extraction prompt:**

> The best phone number or email left by a vendor, recruiter, marketer, or sales caller. Capture exactly what they gave — phone number or email address. Only populate when caller_type is vendor, recruiter, or sales. Leave blank for all other call types.

---

## 39. `debt_collector_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the debt collector who called. Never confirm any patient identity or PHI to this caller. Only populate when caller_type is debt_collector. Leave blank for all other call types.

---

## 40. `debt_collector_company`

- **type**: `string`

**Description / extraction prompt:**

> The company name of the debt collection agency that called. Only populate when caller_type is debt_collector. Leave blank for all other call types.

---

## 41. `debt_collector_callback_number`

- **type**: `string`

**Description / extraction prompt:**

> The callback number left by the debt collector. Must be 10 digits including area code. Only populate when caller_type is debt_collector. Leave blank for all other call types.

---

## 42. `info_gatherer_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the caller who was gathering information, conducting a survey, credentialing, or making a strange or unclear data request. Only populate for this category. Leave blank for all other call types.

---

## 43. `info_gatherer_reason`

- **type**: `string`

**Description / extraction prompt:**

> The reason the information gatherer gave for calling. For example: conducting a survey, credentialing verification, data collection request. Capture exactly what they said. Only populate for this category. Leave blank for all other call types.

---

## 44. `lab_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person calling from a lab, imaging center, blood work facility, or pathology company. Only populate when caller_type is lab or imaging. Leave blank for all other call types.

---

## 45. `lab_company_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the lab, imaging center, or affiliate medical company that called. Only populate when caller_type is lab or imaging. Leave blank for all other call types.

---

## 46. `lab_patient_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the patient the lab or imaging center was calling about. Only populate when caller_type is lab or imaging and a patient name was mentioned. Never share PHI back. Leave blank if no patient name was given.

---

## 47. `lab_call_purpose`

- **type**: `string`

**Description / extraction prompt:**

> Whether the lab or imaging center was sending results or requesting information. Set to sending_results if they were delivering results to the clinic. Set to requesting_info if they were asking for something from the clinic. Only populate when caller_type is lab or imaging. Leave blank for all other call types.

---

## 48. `pharmacy_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person calling from the pharmacy. Only populate when caller_type is pharmacy. Leave blank for all other call types.

---

## 49. `pharmacy_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the pharmacy that called. For example: CVS on Main Street, Walgreens, Rite Aid. Only populate when caller_type is pharmacy. Leave blank for all other call types.

---

## 50. `pharmacy_patient_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the patient the pharmacy was calling about. Only populate when caller_type is pharmacy and a patient name was mentioned. Never share PHI back. Leave blank if no patient name was given.

---

## 51. `pharmacy_medication`

- **type**: `string`

**Description / extraction prompt:**

> The medication name and dose the pharmacy was calling about. For example: Sertraline 50mg, Adderall 20mg. Only populate when caller_type is pharmacy. Leave blank for all other call types.

---

## 52. `pharmacy_callback_number`

- **type**: `string`

**Description / extraction prompt:**

> The best callback number for the pharmacy. Must be 10 digits including area code. Only populate when caller_type is pharmacy. Leave blank for all other call types.

---

## 53. `insurance_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person calling from the insurance company. Only populate when caller_type is insurance_company. Leave blank for all other call types.

---

## 54. `insurance_company_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the insurance company that called. Only populate when caller_type is insurance_company. Leave blank for all other call types.

---

## 55. `insurance_call_patient_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the patient the insurance company was calling about. Only populate when caller_type is insurance_company and a patient name was mentioned. Never share PHI back. Leave blank if no patient name was given.

---

## 56. `referral_caller_name`

- **type**: `string`

**Description / extraction prompt:**

> The full name of the person calling from the referring office or outside medical practice. Only populate when caller_type is provider or referral. Leave blank for all other call types.

---

## 57. `referral_office_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the referring office or outside medical practice that called. For example: Dr. Jones Family Practice, Sunrise Medical Center. Only populate when caller_type is provider or referral. Leave blank for all other call types.

---

## 58. `referral_patient_name`

- **type**: `string`

**Description / extraction prompt:**

> The name of the patient being referred by the outside office. Only populate when caller_type is provider or referral and a patient name was mentioned. Leave blank if no patient name was given.

---

## 59. `referral_purpose`

- **type**: `string`

**Description / extraction prompt:**

> Why the referral office or outside practice called. Set to sending_referral if they were sending a new patient referral. Set to requesting_records if they needed records or information. Set to general_inquiry for anything else. Only populate when caller_type is provider or referral. Leave blank for all other call types.

---

## 60. `hipaa_authorization_needed`

- **type**: `string`

**Description / extraction prompt:**

> Whether HIPAA authorization was needed during this call. Set to true if the caller was asking for records, test results, medication info, or clinical notes on behalf of a patient and was not listed as an authorized person. Set to false if no HIPAA issue arose. Leave blank if not applicable.

---

## 61. `hipaa_authorized_caller`

- **type**: `string`

**Description / extraction prompt:**

> Whether the caller was confirmed as an authorized person on the patient file. Set to true if they confirmed they are authorized. Set to false if they are not yet authorized and an e-sign form needs to be sent. Leave blank if no HIPAA check was needed.

---

## 62. `esign_form_requested`

- **type**: `string`

**Description / extraction prompt:**

> Whether an e-sign authorization form was offered and requested during this call. Set to true if caller agreed to receive the e-sign form so they can be added as an authorized person. Set to false if they declined. Leave blank if this was never needed.

---

## 63. `caller_unintelligible`

- **type**: `string`

**Description / extraction prompt:**

> Whether the AI was unable to understand the caller during the call. Set to true if the AI had to ask the caller to repeat themselves more than once and could not understand them clearly. Set to false for all normal calls.

---

## 64. `alternate_sms_number`

- **type**: `string`

**Description / extraction prompt:**

> An alternate phone number provided by the caller for SMS communication when the original number could not receive texts or when the caller could not be understood. Only populate if a different number was given specifically for texting. Must be 10 digits including area code. Leave blank if not applicable.

---

## 65. `admin_task_required`

- **type**: `string`

**Description / extraction prompt:**

> Whether a manual admin task needs to be created and followed up by a human. Set to true when caller could not be understood, transfer failed, HIPAA authorization is pending, urgent personal staff call was received, or any situation requiring human follow up. Set to false when the call was fully handled by AI with no human follow up needed.

---

## 66. `task_type`

- **type**: `string`

**Description / extraction prompt:**

> The type of admin task that needs to be created after this call. Possible values: appointment_booking, reschedule_appointment, callback_followup, refill_request, test_results_request, pharmacy_request, insurance_request, lab_result, lab_request, inbound_referral, debt_collection, vendor_message, recruiter_message, personal_staff_message, urgent_personal_staff_message, information_request, transfer_failed, hipaa_authorization_pending, caller_unintelligible, wrong_number. Leave blank if no task is needed.

---

## 67. `visit_type`

- **type**: `string`

**Description / extraction prompt:**

> The type of visit the patient is booking. Extract from what the caller said about why they are coming in. Possible values: therapy, psychiatry, med_management, follow_up, evaluation, intake, symptom_flare, check_in, other. If the caller did not specify and they are a new patient, set to intake. If the caller did not specify and they are an existing patient, set to follow_up. If completely unclear, leave blank.

---

## 68. `refill_medication`

- **type**: `string`

**Description / extraction prompt:**

> The name of the medication the patient is requesting a refill for. Only populate when call_outcome is refill_request. Capture exactly as the caller said it. Examples: Sertraline, Lexapro, Adderall XR. Leave blank if no refill was discussed.

---

## 69. `refill_dose`

- **type**: `string`

**Description / extraction prompt:**

> The dose of the medication being refilled, including units. Only populate when call_outcome is refill_request. Examples: 50mg, 20mg, 10mg twice daily. Leave blank if dose was not provided or no refill was discussed.

---

## 70. `refill_pharmacy`

- **type**: `string`

**Description / extraction prompt:**

> The pharmacy the patient wants the refill sent to, including location if mentioned. Only populate when call_outcome is refill_request. Examples: CVS on Main Street, Walgreens 24 hour, Rite Aid downtown. Leave blank if no refill was discussed.

---

## 71. `test_type`

- **type**: `string`

**Description / extraction prompt:**

> The type of test or lab work the patient is asking results about. Only populate when call_outcome is test_results. Capture exactly as the caller described it. Examples: blood work, thyroid panel, genetic testing, urine screen. Leave blank if no test results were discussed.

---

## 72. `test_date`

- **type**: `string`

**Description / extraction prompt:**

> The approximate date the test or lab work was performed, as stated by the caller. Format as YYYY-MM-DD if a specific date was given. If only approximate (last week, two weeks ago), capture the phrase. Only populate when call_outcome is test_results. Leave blank otherwise.

---

## 73. `transfer_attempted`

- **type**: `string`

**Description / extraction prompt:**

> Whether the agent attempted to transfer the call to admissions during this conversation. Set to true if the agent reached the transfer step for any reason (provider, in-program patient, caller asked for human, unidentifiable caller). Set to false otherwise.

---

## 74. `booking_intent`

- **type**: `string`

**Description / extraction prompt:**

> The type of booking action the caller wanted, if any. Possible values: new (brand new appointment for a new or existing patient), reschedule (moving an existing appointment to a new date or time), cancel (cancelling an existing appointment with no replacement), none (no booking discussed). Critical for n8n routing — never leave blank if any appointment-related action was discussed.

---

## 75. `relationship_to_patient`

- **type**: `string`

**Description / extraction prompt:**

> When the caller is calling on behalf of someone else, the relationship of the caller to the patient. Examples: mother, father, son, daughter, spouse, partner, caregiver, friend, guardian. Only populate when is_on_behalf is true. Leave blank if calling for themselves.

---

## 76. `referring_provider_name`

- **type**: `string`

**Description / extraction prompt:**

> If a healthcare provider referred the patient, the name of that provider. Examples: Dr. Smith, Dr. Patel at Westside Family Medicine. Only populate if a referring provider was specifically mentioned. Leave blank otherwise. This is different from referral_source which captures how they generally heard about Impact Minds.

---

## 77. `urgency`

- **type**: `string`

**Description / extraction prompt:**

> How urgent the patient describes their need to be seen. Possible values: routine (no rush, scheduling normally), soon (this week if possible), urgent (today or tomorrow if possible), crisis (immediate help needed — but note that crisis cases should have been redirected to 911 at the start of the call). Leave blank if urgency was not discussed or implied.

---

## 78. `is_after_hours_call`

- **type**: `string`

**Description / extraction prompt:**

> Whether the call came in outside of business hours. This should be set from a dynamic variable passed in by the inbound call handler if available. Set to true if the call started outside the clinic's normal operating hours. Set to false if during business hours. If unknown, leave blank.

---

## 79. `patient_zip`

- **type**: `string`

**Description / extraction prompt:**

> The patient's home zip code if mentioned during the call. 5-digit US zip code format (e.g., 90210). Leave blank if not collected.

---

## 80. `insurance_changed`

- **type**: `string`

**Description / extraction prompt:**

> Whether existing patient said their insurance changed. true if changed and new insurance collected. false if same. Blank if not an existing patient call.

---

## 81. `appointment_cancelled_date`

- **type**: `string`

**Description / extraction prompt:**

> Date of appointment being cancelled or replaced. Format YYYY-MM-DD. Only when call_outcome is appointment_cancelled or appointment_rescheduled.

---

## 82. `appointment_cancelled_time`

- **type**: `string`

**Description / extraction prompt:**

> Time of appointment being cancelled or replaced. Only when call_outcome is appointment_cancelled or appointment_rescheduled.

---
