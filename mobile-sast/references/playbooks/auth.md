# Biometrics and local authorization

Start at the operation that releases a secret or authorizes a transaction. Follow its callers back to the prompt, then forward to the actual use of a key or server-issued authorization.

On Android inspect the key policy alongside the CryptoObject passed to the prompt. On iOS inspect LAContext use alongside SecItem access controls. Establish what remains possible after a previous unlock.

**Triage example.** A prompt appears on screen but the sensitive operation has a separate entry point. Examine whether that entry point enforces the same requirement.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0326` — References to APIs Allowing Fallback to Non-Biometric Authentication
- `MASTG-TEST-0327` — References to APIs for Event-Bound Biometric Authentication
- `MASTG-TEST-0328` — References to APIs Detecting Biometric Enrollment Changes
- `MASTG-TEST-0329` — References to APIs Enforcing Authentication without Explicit User Action
- `MASTG-TEST-0330` — References to APIs for Keys used in Biometric Authentication with Extended Validity Duration

### iOS

- `MASTG-TEST-0266` — References to APIs for Event-Bound Biometric Authentication
- `MASTG-TEST-0268` — References to APIs Allowing Fallback to Non-Biometric Authentication
- `MASTG-TEST-0270` — References to APIs Detecting Biometric Enrollment Changes
