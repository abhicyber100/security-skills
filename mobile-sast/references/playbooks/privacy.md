# Permissions, tracking and purpose declarations

Select a protected data category and find the shipping code or SDK that requests it. Identify the purpose, consent state and recipient.

Inspect release initialization order, target-specific manifests, declared tracking domains and extension capabilities. Compare actual source-visible handling with the app’s declarations.

**Triage example.** A dependency can declare a capability that no reachable release feature uses. Record the excess declaration separately from any claim of collection.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0254` — Dangerous App Permissions
- `MASTG-TEST-0318` — References to SDK APIs Known to Handle Sensitive User Data

### iOS

- `MASTG-TEST-0281` — Undeclared Known Tracking Domains
- `MASTG-TEST-0360` — Purpose String Accuracy for Reachable Protected Resource Access
- `MASTG-TEST-0362` — Entitlements for Unjustified Capability Exposure
