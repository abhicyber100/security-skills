# IPC, deep links, WebViews and UI surfaces

Pair the declared external surface with its actual handler. For a WebView identify the specific instance, document origin, registered bridge and reachable native operation.

Resolve permissions, input normalization and authorization at the operation. Check alternate dispatch paths, extension targets and shared-code bindings. Trace data to the recipient when inspecting clipboard, keyboard or notifications.

**Triage example.** An exported component can be intentional. The decisive evidence is what an admitted caller can read or change and which guard constrains it.

## Choose a test

Use the test ID with the review planner for evidence criteria and available remediation mappings.

### android

- `MASTG-TEST-0250` — References to Content Provider Access in WebViews
- `MASTG-TEST-0252` — References to Local File Access in WebViews
- `MASTG-TEST-0258` — References to Keyboard Caching Attributes in UI Elements
- `MASTG-TEST-0291` — References to Screen Capturing Prevention APIs
- `MASTG-TEST-0315` — Sensitive Data Exposed via Notifications
- `MASTG-TEST-0316` — App Exposing User Authentication Data in Text Input Fields
- `MASTG-TEST-0334` — Native Code Exposed Through WebViews
- `MASTG-TEST-0340` — References to Overlay Attack Protections
- `MASTG-TEST-0355` — References to Unauthorized Database Access through Content Providers
- `MASTG-TEST-0357` — References to Oversharing of File-Based Content Providers
- `MASTG-TEST-0364` — Exported And Unprotected Activities That Expose Sensitive Functionality
- `MASTG-TEST-0365` — Exported And Unprotected Services That Expose Sensitive Functionality
- `MASTG-TEST-0366` — Exported And Unprotected Broadcast Receivers That Expose Sensitive Functionality
- `MASTG-TEST-0381` — References to Insecure PendingIntent Creation
- `MASTG-TEST-0393` — Use of Unverified App Links
- `MASTG-TEST-0394` — Missing Input Validation in Custom URL Scheme Handlers
- `MASTG-TEST-0403` — References to Accessibility Data Sensitivity APIs

### iOS

- `MASTG-TEST-0276` — Use of the iOS General Pasteboard
- `MASTG-TEST-0278` — Pasteboard Contents Not Cleared After Use
- `MASTG-TEST-0279` — Pasteboard Contents Not Expiring
- `MASTG-TEST-0280` — Pasteboard Contents Not Restricted to Local Device
- `MASTG-TEST-0331` — Use of Deprecated WebView APIs
- `MASTG-TEST-0332` — Attacker-Controlled URI in WebViews
- `MASTG-TEST-0333` — Overly Broad File Read Access in WebViews
- `MASTG-TEST-0335` — WebView File Origin Access Relaxed by Configuration
- `MASTG-TEST-0346` — References to APIs Hiding Sensitive Data in Text Input Fields
- `MASTG-TEST-0370` — Missing Input Validation in Custom URL Scheme Handlers
- `MASTG-TEST-0371` — Missing Source Validation in Custom URL Scheme Handlers
- `MASTG-TEST-0376` — References to Native Bridge APIs in WebViews
- `MASTG-TEST-0377` — References to `evaluateJavaScript` Used as Bridge Reply in `WKScriptMessageHandler`
- `MASTG-TEST-0378` — References to Password Fields in WebView-Loaded HTML
- `MASTG-TEST-0379` — References to `evaluateJavaScript` Without Content World Isolation
- `MASTG-TEST-0380` — References to `evaluateJavaScript` Writing Sensitive Data into WebView DOM
- `MASTG-TEST-0389` — References to the App-Wide Restriction of Custom Keyboards
- `MASTG-TEST-0390` — Full Access Requested by a Custom Keyboard Extension
- `MASTG-TEST-0395` — Missing Input Validation in Universal Link Handlers
