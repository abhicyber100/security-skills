# Transport policy and trust callbacks

Choose a real request builder. Follow its base URL and client factory to the release transport and domain-specific configuration.

Resolve Android network-security-config inheritance or Apple ATS scope. Read custom trust handlers through their return or completion paths. Confirm whether this client uses the platform policy at all.

**Triage example.** A broad exception is a configuration observation. To report sensitive cleartext transfer, also establish that a shipping request sends those fields to the affected destination.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0217` — Insecure TLS Protocols Explicitly Allowed in Code
- `MASTG-TEST-0233` — Hardcoded HTTP URLs
- `MASTG-TEST-0234` — Missing Implementation of Server Hostname Verification with SSLSockets
- `MASTG-TEST-0235` — Android App Configurations Allowing Cleartext Traffic
- `MASTG-TEST-0242` — Missing Certificate Pinning in Network Security Configuration
- `MASTG-TEST-0243` — Expired Certificate Pins in the Network Security Configuration
- `MASTG-TEST-0282` — Unsafe Custom Trust Evaluation
- `MASTG-TEST-0283` — Incorrect Implementation of Server Hostname Verification
- `MASTG-TEST-0284` — Incorrect SSL Error Handling in WebViews
- `MASTG-TEST-0285` — Outdated Android Version Allowing Trust in User-Provided CAs
- `MASTG-TEST-0286` — Network Security Configuration Allowing Trust in User-Provided CAs
- `MASTG-TEST-0295` — GMS Security Provider Not Updated

### iOS

- `MASTG-TEST-0321` — Hardcoded HTTP URLs
- `MASTG-TEST-0322` — App Transport Security Configurations Allowing Cleartext Traffic
- `MASTG-TEST-0323` — Uses of Low-Level Networking APIs for Cleartext Traffic
- `MASTG-TEST-0342` — References to Weak ATS TLS Policy Exceptions in Info.plist
- `MASTG-TEST-0343` — URLSession TLS Protocol Configuration
- `MASTG-TEST-0344` — Network.framework TLS Protocol Configuration
- `MASTG-TEST-0345` — Embedded or Third-party TLS Stack Configuration
- `MASTG-TEST-0385` — Missing Certificate Pinning in ATS
- `MASTG-TEST-0396` — References to URLSessionDelegate Bypassing Certificate Validation
- `MASTG-TEST-0397` — References to WKNavigationDelegate Bypassing Certificate Validation
