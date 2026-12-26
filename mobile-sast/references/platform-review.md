# Evidence to collect by review surface

## Android release configuration

Identify the application module, product flavor, build type, target SDK, minimum SDK, and modules packaged with it. Prefer an existing matching merged manifest. Otherwise trace main, library and variant manifests, merge directives, placeholders, resource qualifiers, and Gradle overrides. State which effective values remain uncertain. Test fixtures and debug-only trust settings often resemble production defects.

| Surface | Inspect together | Decision to make |
| --- | --- | --- |
| Storage and backup | Data classification at the writer, storage location, backup enablement, full-backup and data-extraction rules | Which data can actually enter cloud backup or device transfer on the supported releases? Check both rule formats. |
| Platform boundaries | Component declarations, export defaults, intent filters, required permissions, provider grants, and entry-point validation | Which external caller can reach the operation, with what data and authority? Check the actual permission protection level. |
| Web content | URL construction, navigation callbacks, origin restrictions, bridge registration, content and file access settings | Can untrusted content reach a privileged bridge or local resource in the same WebView instance? |
| Networking | Manifest network policy, per-domain overrides, trust anchors, and client-specific validation | Which client and hostname use the exception in the release build? Include native and third-party networking paths. |
| Authentication and key use | Sensitive operation, biometric prompt result, Keystore key policy, credential fallback, server-side assumptions | Is confirmation bound to the action or key operation where the app requires it? Record server checks as unknown when absent. |
| Privacy and leakage | Logging wrappers, crash reporting, clipboard writes, background previews, permissions and SDK initialization | Which classified field reaches which recipient or persistent surface, under which consent state? |
| Code and resilience | Build flags, debug endpoints, dependency lockfiles, dynamic loading and origin checks | Is the behavior packaged and reachable in release? Assess resilience controls against the app's stated protection requirements. |

## Apple release configuration

Identify the scheme, target, configuration, supported OS versions, extensions and shared containers. Resolve build-setting substitution, xcconfig inheritance, conditional compilation, target membership, Info.plist generation and entitlement selection. An entitlement source file alone cannot establish the entitlements granted to a signed build.

| Surface | Inspect together | Decision to make |
| --- | --- | --- |
| Storage | Classification of written values, file protection attributes, backup exclusions, Keychain item accessibility, access control and access groups | Who needs access, when is it available, and can sensitive data travel through backup, sync or a shared group? |
| Platform boundaries | URL scheme and universal-link handlers, scene delegates, extension input and app-group readers | Trace inbound values to navigation or privileged operations and inspect authorization at the destination. |
| Web content | WKWebView configuration, script handlers, loaded origins, file read scope and navigation delegates | Does the same web view combine untrusted content with privileged native messages or excessive file scope? |
| Networking | ATS exceptions, URLSession challenge handlers, third-party transports and release host configuration | Resolve the actual domain and trust decision, including error and fallback paths. |
| Authentication and key use | LocalAuthentication policy, Keychain access controls, key retrieval, and privileged operation | Does the policy protect the specific secret or action? Distinguish device-owner authentication from server authorization. |
| Privacy and leakage | Privacy manifests, usage descriptions, SDK initialization, telemetry fields, pasteboard and scene backgrounding | Reconcile declarations with source-visible collection, destination, consent and retention. |
| Code and resilience | Target membership, build flags, dependency resolution, app extensions and release diagnostics | Identify which risky behavior ships. Record signing or distribution properties as unresolved when source cannot establish them. |

## Calibration examples

An Android manifest containing an allowBackup attribute is a review lead. Resolve its Boolean value, applicable OS policy, rules for each transfer mode, and whether sensitive files fall within the included paths before assigning impact.

An iOS debug target may have an ATS exception while the shipping target uses a different generated plist. Locate the release target's selected settings before filing a release finding. If release generation inputs are missing, report the gap.

For a client that invokes an established cryptographic library, inspect key storage, nonce lifecycle, error handling, and whether callers follow the library contract. Confine the review to implementation and configuration.
