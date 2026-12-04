# AI referral analytics and conversion intelligence

GA4 property: G-XZMNVJH2XX. No analytics starts before opt-in. New events are separate from legacy click events; never sum both event families. Use `tpd_lead_intent` as the canonical new click metric. Neither event family represents completed forms, booked appointments or closed sales.

## Event contract
- `ai_referral_landing`: recognized referrer hostname or allowlisted utm_source; parameters ai_provider, attribution_evidence, content_topic, page_path. Counts page landings, not unique people or sessions.
- `tpd_lead_intent`: one event per qualifying anchor click; intent_type assessment, attorney_referral, attorney_portal, appointment, phone or email; content_topic and page_path; optional AI provider and evidence on the current page only.
- Missing referrer or tag means unknown, not necessarily direct or non-AI. UTM is self-reported and can be spoofed. No cross-page AI persistence is implemented. Use GA4 session acquisition for session-level analysis.

## GA4 setup (manual, not performed)
Register event-scoped custom dimensions ai_provider, attribution_evidence, content_topic, intent_type and page_path if needed. Build explorations by event name, landing page, session source/medium and intent type. Do not mark all clicks as completed lead conversions. Verify enhanced measurement settings and URL/query redaction in GA4; this code does not control all Google-collected metadata.

## Actual conversion verification
Configure Jotform completion measurement only after confirming successful submission, consent and deduplication; never send names, addresses, phone numbers, email addresses or form answers to GA4. Reconcile aggregate completed assessments and attorney referrals with form records. Appointment booking and signed listings require separate verified outcomes. Windsor.ai GA4 connection and reports remain pending.

## Release checklist
Test reject, accept, reload, revoke, recognized and spoofed domains, tagged URLs, unknown sources, each CTA, duplicate event counts, mobile and browser behavior, GA4 DebugView and network payloads. Compare legacy and new click metrics separately. No production deployment or live GA4 changes are part of this PR.
