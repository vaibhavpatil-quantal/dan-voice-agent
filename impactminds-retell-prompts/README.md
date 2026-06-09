# Impact Minds — Retell Agent Prompts

Extracted from `final-version-offtopic-gaurdrails.json` on agent version **1** (off-topic-gaurdrails).

This repo is the **source of truth for every LLM-facing prompt** in the Impact Minds Retell agent — global system prompt, per-node instructions, edge transition prompts, tool descriptions, and post-call analysis extraction prompts.

## Structure

| Path | What's in it |
|------|--------------|
| `agent_meta.md` | Agent ID, version, voice, webhook URL, etc. |
| `global_prompt.md` | The agent's top-level system prompt (persona, policies, guardrails) |
| `nodes/` | One markdown file per conversation flow node, with its instruction text + transition prompts |
| `tools/` | LLM-facing description and parameters schema for each function tool |
| `analysis/` | Post-call analysis prompts (success, summary, sentiment) + per-field extraction prompts |

## Node inventory

| # | Name | Type | Edges |
|---|------|------|-------|
| 00 | Welcome & Safety Message | `conversation` | 1 |
| 01 | End Call | `end` | 0 |
| 02 | Caller Type Classifier | `conversation` | 7 |
| 03 | Affiliate Handler (Pharmacy/Insurance/Lab/Referral) | `conversation` | 1 |
| 04 | Self or On Behalf | `conversation` | 4 |
| 05 | Transfer Node | `conversation` | 1 |
| 06 | Third Party Handler | `conversation` | 1 |
| 07 | New or Existing Patient | `conversation` | 2 |
| 08 | Guardian Details | `conversation` | 1 |
| 09 | New Patient Intake | `conversation` | 1 |
| 10 | Existing Patient Verify | `conversation` | 8 |
| 11 | Appointment Intent | `conversation` | 2 |
| 12 | Booking Flow | `conversation` | 2 |
| 13 | Objection Handling | `conversation` | 3 |
| 14 | Callback Scheduling | `conversation` | 1 |
| 15 | Refill or Test Results | `conversation` | 1 |
| 16 | Info Seeker | `conversation` | 4 |
| 17 | Insurance Intake | `conversation` | 2 |
| 18 | Cancellation | `conversation` | 2 |
| 19 | Check Availability | `function` | 1 |
| 20 | Lookup Patient | `function` | 3 |
| 21 | Existing Patient - Reschedule | `conversation` | 2 |
| 22 | Existing Patient - New Appointment | `conversation` | 1 |
| 23 | Check Appointment | `function` | 2 |
| 24 | Cancel Appointment Tool | `function` | 2 |
| 25 | Transfer Call | `transfer_call` | 0 |
| 26 | Transfer Failed - Graceful Fallback | `conversation` | 1 |

## Tools inventory

- **`check_availability`** — `POST https://n8n.srv1195750.hstgr.cloud/webhook/check-availability`
- **`lookup_patient`** — `POST https://n8n.srv1195750.hstgr.cloud/webhook/lookup-patient`
- **`check_appointment`** — `POST https://n8n.srv1195750.hstgr.cloud/webhook/check-appointment`
- **`cancel_appointment`** — `POST https://n8n.srv1195750.hstgr.cloud/webhook/cancel-appointment`

## How to use

- Edit prompts here, review via PRs, then paste back into Retell when promoting a new version.
- Tag releases (e.g., `v11-reschedule-cancel`) to mirror Retell agent versions.
- For diffs across Retell versions, re-run the extraction script and commit.