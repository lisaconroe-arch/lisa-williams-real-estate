# Property assessment conversion verification
Form: 262867538347068. GA4 property: 563268817. Website stream tag: G-XZMNVJH2XX.
Current website click events are intent only. Do not mark them as completed leads.
## Implementation gate
Obtain authorized access to Jotform settings and GA4 Admin. Prefer a supported Jotform successful-submission integration that fires only after accepted submission and honors analytics consent. If using a server-side webhook, verify the submission against Jotform's authenticated API, deduplicate by submission ID in durable storage, and use a server-only GA4 Measurement Protocol secret. Do not send names, email, phone, addresses, form answers or raw URLs to GA4. Do not count a public thank-you page visit as proof of submission. Do not send server-side analytics without a valid consent signal. No secrets in repository.
## Acceptance tests
1. With permission, create one clearly labeled synthetic test submission; confirm the record exists in Jotform.
2. Confirm exactly one property_assessment_submitted event in GA4 DebugView or Realtime for the consented test, then confirm reporting after processing. Mark only the successful event as a key event in GA4 Admin.
3. Test click without submission, validation failure, cancellation, refresh and replay: no completed event or duplicate.
4. Test analytics rejection: no analytics event, but the form still accepts the inquiry.
5. Reconcile GA4 consented event counts with Jotform accepted submissions; report Jotform as the lead source of truth and GA4 as consent-limited attribution.
## Current blockers
No authenticated Jotform form administration or GA4 Admin write access established. Windsor.ai lists both GA4 and Search Console active but blocks reads because two accounts exceed the free-plan limit of one. No live test submission or conversion configuration performed. Resolve access before claiming successful conversion tracking.
