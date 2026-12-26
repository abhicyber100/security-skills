# Release diagnostics, signing and hardening

Start from the release protection requirement and asset. Locate build settings, entitlement selection, debug diagnostics and existing artifact metadata.

Establish target membership and effective configuration. Separate properties directly visible in source from properties that require inspecting an existing signed or compiled artifact.

**Triage example.** A debug entitlement in a development profile does not establish the distribution profile grants it. Record missing release evidence.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0224` — Usage of Insecure APK Signature Version
- `MASTG-TEST-0225` — Usage of Insecure APK Signature Key Size
- `MASTG-TEST-0226` — Debuggable Flag Enabled in the AndroidManifest
- `MASTG-TEST-0227` — Debugging Enabled for WebViews
- `MASTG-TEST-0247` — References to APIs for Detecting Secure Screen Lock
- `MASTG-TEST-0265` — References to StrictMode APIs
- `MASTG-TEST-0288` — Debugging Symbols in Native Binaries
- `MASTG-TEST-0324` — References to Root Detection Mechanisms
- `MASTG-TEST-0338` — References to Storage Integrity Check APIs
- `MASTG-TEST-0352` — References to Debugging Detection APIs
- `MASTG-TEST-0368` — Insufficient Obfuscation of Security-Relevant Java/Kotlin Code
- `MASTG-TEST-0369` — Insufficient Obfuscation of Security-Relevant Native Code

### iOS

- `MASTG-TEST-0219` — Testing for Debugging Symbols
- `MASTG-TEST-0220` — Usage of Outdated Code Signature Format
- `MASTG-TEST-0240` — Jailbreak Detection in Code
- `MASTG-TEST-0248` — References to APIs for Detecting Secure Screen Lock
- `MASTG-TEST-0261` — Debuggable Entitlement Enabled in the entitlements.plist
- `MASTG-TEST-0358` — Implementation Details Exposure Through Logging APIs
- `MASTG-TEST-0387` — References to Storage Integrity Check APIs
- `MASTG-TEST-0391` — Insufficient Obfuscation of Security-Relevant Native Code
- `MASTG-TEST-0401` — References to Debugging Detection APIs
