# Persistence, backup, sharing and logs

Pick a sensitive field and trace every reachable writer, including telemetry and crash reporting. Resolve each destination and its readers.

Map Android files to actual backup domains and transfer rules. On Apple check container ownership, file protection and backup attributes at creation. Follow logger adapters into the configured release sink.

**Triage example.** An excluded directory only protects data written under that path. Follow shared helper defaults and alternate destinations before closing the issue.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0202` — References to APIs and Permissions for Accessing External Storage
- `MASTG-TEST-0231` — References to Logging APIs
- `MASTG-TEST-0262` — References to Backup Configurations Not Excluding Sensitive Data

### iOS

- `MASTG-TEST-0215` — Sensitive Data Not Marked For Backup Exclusion
- `MASTG-TEST-0297` — Sensitive Data Exposure Through Logging APIs
- `MASTG-TEST-0300` — References to APIs for Storing Unencrypted Data in Private Storage
- `MASTG-TEST-0303` — References to APIs for Storing Unencrypted Data in Shared Storage
- `MASTG-TEST-0313` — References to APIs for Preventing Keyboard Caching of Text Fields
- `MASTG-TEST-0388` — References to Sensitive Data Stored Unprotected in Shared App Group Containers
