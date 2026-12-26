# Cryptographic API use and key management

Find the caller responsible for protecting a specific field or authenticating a message. Record which established library it invokes and where its key comes from.

Follow key generation, storage, use, rotation and error handling across wrappers. Check implementation parameters against the established library contract. Record identifiers and purposes while redacting secrets.

**Triage example.** A hardcoded public verification key and a bundled private signing key have different security properties. Establish which operation consumes the material.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0204` — Insecure Random API Usage
- `MASTG-TEST-0205` — Non-random Sources Usage
- `MASTG-TEST-0208` — Insufficient Key Sizes
- `MASTG-TEST-0212` — Use of Hardcoded Cryptographic Keys in Code
- `MASTG-TEST-0221` — Broken Symmetric Encryption Algorithms
- `MASTG-TEST-0232` — Broken Symmetric Encryption Modes
- `MASTG-TEST-0307` — References to Asymmetric Key Pairs Used For Multiple Purposes
- `MASTG-TEST-0312` — References to Explicit Security Provider in Cryptographic APIs

### iOS

- `MASTG-TEST-0209` — Insufficient Key Sizes
- `MASTG-TEST-0210` — Broken Symmetric Encryption Algorithms
- `MASTG-TEST-0211` — Broken Hashing Algorithms
- `MASTG-TEST-0213` — Use of Hardcoded Cryptographic Keys in Code
- `MASTG-TEST-0214` — Hardcoded Cryptographic Keys in Files
- `MASTG-TEST-0311` — Insecure Random API Usage
- `MASTG-TEST-0317` — Broken Symmetric Encryption Modes
