# Data handling, dependencies and build controls

Start with a shipping input decoder, database operation, native library or resolved dependency. Identify its owner and release configuration.

For parsers trace input origin through validation to consumption. For dependencies match the resolved identity and affected version range. For native hardening retain artifact provenance and architecture.

**Triage example.** A package version in a development lockfile or an example application may differ from the release dependency graph.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0222` — Position Independent Code (PIC) Not Enabled
- `MASTG-TEST-0223` — Stack Canaries Not Enabled
- `MASTG-TEST-0245` — References to Platform Version APIs
- `MASTG-TEST-0272` — Identify Dependencies with Known Vulnerabilities in the Android Project
- `MASTG-TEST-0274` — Dependencies with Known Vulnerabilities in the App's SBOM
- `MASTG-TEST-0337` — References to Object Deserialization of Untrusted Data
- `MASTG-TEST-0339` — SQL Injection in Content Providers
- `MASTG-TEST-0372` — Implicit Intents Used for Internal App Communication
- `MASTG-TEST-0374` — References to Implicit Intents Carrying Sensitive Extras
- `MASTG-TEST-0392` — References to Enforced Updating APIs
- `MASTG-TEST-0398` — References to WebViewClient URL Loading Handlers
- `MASTG-TEST-0399` — SafeBrowsing Disabled

### iOS

- `MASTG-TEST-0228` — Position Independent Code (PIC) not Enabled
- `MASTG-TEST-0229` — Stack Canaries Not enabled
- `MASTG-TEST-0230` — Automatic Reference Counting (ARC) not enabled
- `MASTG-TEST-0273` — Identify Dependencies with Known Vulnerabilities by Scanning Dependency Managers Artifacts
- `MASTG-TEST-0275` — Dependencies with Known Vulnerabilities in the App's SBOM
- `MASTG-TEST-0383` — References to Enforced Updating APIs
- `MASTG-TEST-0386` — References to Object Deserialization of Untrusted Data
