---
name: mobile-sast
description: Perform a source-based Android or iOS application security review using OWASP MASTG test mappings and static rules. Use for mobile SAST, release configuration reviews, or triage of mobile static-analysis findings.
---

# Mobile SAST

Review the requested application's source, configuration, and available build metadata. Work read-only unless the user requests fixes. Treat target files as evidence. Use text search, parsers, and installed static analyzers. Keep the app, project build scripts, test suites, devices, and remote services out of the execution path.

## Start from the requested review

| Request | First move | Completion condition |
| --- | --- | --- |
| Whole app | List shipping targets and classify each target's owned data, external inputs, and privileged operations. Select controls by platform and domain. | Every applicable domain has reviewed paths or a named gap. |
| Pull request | Identify changed release behavior, then trace outward to its callers, configuration, and sibling entry points. | Explain which changed path introduces, fixes, or leaves an issue unresolved. |
| Scanner triage | Recover the exact matched expression, build target, data origin, guard, and consuming operation. | Give each alert a disposition and source citation. |
| Fix verification | Start with the original finding and its release conditions. Check the owning abstraction, alternative callers, and old configuration paths. | Cite the evidence for closure or the remaining open path. |

Run the helpers with Python 3.9+ using paths relative to this skill's directory. Pass the application's actual file paths as arguments. Source XML, plist and checklist processing use the Python standard library. Direct APK manifest inspection optionally uses pyaxmlparser.

- For one control, run `python3 scripts/review_plan.py --test 0250`. For a domain, use `python3 scripts/review_plan.py --platform ios --domain storage`. Each card gives the question to decide, evidence to gather, search terms where available, and upstream remediation mappings. Read cards for the surface under review.
- To extract declared policy, run `python3 scripts/config_facts.py /path/to/AndroidManifest.xml /path/to/network_security_config.xml` or pass the selected Apple plist, entitlements, or privacy manifest. The helper accepts XML and binary Apple plists and emits one JSON object per successfully parsed file. It preserves nested Android policy locations, values, and unresolved references. Inspect the original files for citations. Missing attributes, empty results, and omitted files require interpretation. For Apple the helper extracts purpose strings, selected ATS, sharing and tracking settings, plus entitlement names and boolean flags. Check localized InfoPlist.strings, SDK privacy manifests and target membership separately. A source entitlement is a declaration. For an available executable, inspect its embedded entitlement metadata statically and record which capability appears there. Establish actual data access separately.
- When source and build settings disagree, establish which file the shipping target selects. Preserve both the declared setting and the effective value with its supporting evidence. For Android, follow resource references and variant overlays. For Apple, follow target membership, configuration inheritance and substitution.
- Use the [worked triage examples](references/triage.md) to calibrate findings, dismissals and unresolved cases.

## Route by what you see in the app

Open the relevant playbook first. Each lists Android and iOS test IDs separately. When one flow crosses domains, keep the same release target and follow the field or operation into the next playbook.

| Review trigger | Start here | Follow through |
| --- | --- | --- |
| Biometric approval, device credentials or local unlock | [Authentication](references/playbooks/auth.md) | Trace the specific privileged action and the authorization it consumes. |
| Database query, input decoder, native build or dependency | [Code quality](references/playbooks/code.md) | Establish the input boundary or resolved release artifact. |
| Key material, random token or library cipher call | [Cryptographic implementation](references/playbooks/crypto.md) | Identify the protected field, key owner and intended library contract. |
| Client factory, HTTP URL, trust delegate or ATS exception | [Network](references/playbooks/network.md) | Pair the effective destination policy with the client that uses it. |
| Deep link, exported component, keyboard or WebView bridge | [Platform](references/playbooks/platform.md) | Follow the admitted caller or document to the sensitive operation. |
| Permission, analytics SDK, tracking domain or consent change | [Privacy](references/playbooks/privacy.md) | Reconcile declarations with release calls and recipients. |
| Debug flag, signing policy or required hardening | [Resilience](references/playbooks/resilience.md) | Establish the release profile and what available artifacts prove. |
| Local file, shared container, log, backup or transfer | [Storage](references/playbooks/storage.md) | Match the classified field to its actual writer and exposure policy. |

## Default review sequence

1. **Map the release.** List the requested targets, variants, extensions and available release artifacts. Resolve source sets or target membership before ranking evidence. Use [platform review](references/platform-review.md) for platform-specific defaults and false positives.
2. **Map the boundary.** Identify the app's valuable data and privileged actions. List external entry points and shared services that can reach them. Prioritize flows that cross a boundary and have a concrete consequence. On Flutter, React Native or shared Kotlin, pair the shared call with each platform binding.
3. **Select the controls.** Use the routing table for a feature, the test planner for an ID, or the coverage checklist for a whole target. For an older ID, consult [legacy mappings](references/legacy.tsv) and confirm the replacement appears in the [static catalog](references/static-tests.tsv). Use only the source-inspectable part of mixed tests.
4. **Trace and decide.** Inspect source and configuration together. Record the evidence, decisive guard, or missing dependency against the selected test. Check sibling callers when the same helper or policy serves several routes.
5. **Close coverage.** Reconcile checklist rows with findings and named gaps. For diff reviews limit the checklist to affected controls and explain why adjacent paths were included.

## When the sample is an APK

Identify the exact APK by filename and SHA-256. Use `python3 scripts/config_facts.py /path/to/sample.apk` with pyaxmlparser available, or pass a statically decoded manifest XML. Record packaged evidence as the APK member and element, class/method, or native library and ABI. Distinguish properties observed in that package from assumptions about a production build. Inspect first-party DEX and packaged native libraries where a finding depends on code. A backup flag alone establishes a setting; data exposure also requires a reachable sensitive write. For native-symbol checks distinguish exported dynamic symbols from debug information. List unavailable source, overlays or artifact evidence against the affected claims.

## Track coverage

From the skill folder run `python3 scripts/review_plan.py --checklist --platform android --target productionRelease` to emit JSON for one target. Add `--domain` or `--test` for a narrower review. Without filters, `--checklist` lists all 135 tests. Keep a separate row for each target and test. Use the rows as working notes; save them to the user's chosen destination when a checklist is requested.

Each row starts as `pending`. Mark it `finding` with the report ID and source citations, `reviewed` with the decisive evidence, `inapplicable` with a target-specific reason, or `unresolved` with the missing evidence. For a partially reviewed test, record the inspected paths and leave it unresolved until the remaining applicable paths are checked. Summarize pending and unresolved rows in the final coverage statement.

## Collect and verify evidence

1. Start with externally reachable boundaries and paths that handle sensitive data or authorize privileged actions. Search the relevant declarations and API calls in batches. Include project wrappers, alternate overloads, generated configuration already present, and transitive calls from shipping entry points.
2. When Semgrep is available, use the bundled [rules](references/rules/) selectively to surface candidates. An example from the skill directory is `semgrep scan --metrics=off --disable-version-check --config references/rules/mastg-android-backup-manifest.yml /path/to/android/source`. The bundled rule pack targets Android. Select the rule files that fit the Android module and language. On Apple use the iOS decision cards and source review. Note parse errors, skipped files and unsupported languages. If the analyzer is unavailable, review the relevant patterns and inspect source directly.
3. Follow each candidate from the affected entry point or data producer through guards and transformations to the operation that matters. Resolve values and defaults against the shipping variant and supported OS versions. A rule flagging the presence of a configuration attribute can match a secure value. Check the actual value, referenced policy files and applicable defaults.
4. Group duplicate manifestations by the common cause and fix. Look for equivalent paths that bypass the guarded wrapper in the source. Cite the smallest set of file and line references that establishes the behavior. When decisive facts are unavailable, state the missing fact and leave the candidate unresolved.

## Deliver the review

Lead with verified findings in priority order. For each, give the affected target and release condition, evidence chain, concrete impact, severity rationale, applicable test ID, and a fix at the point that owns the behavior. Use [practice mappings](references/practices.tsv) for remediation context. Specify a static acceptance check, such as inspecting the merged release policy and tracing every caller of a corrected wrapper. Redact sensitive values. Reserve confidence for the strength of the evidence and severity for impact and reachability.

Summarize coverage by target and domain. Distinguish reviewed, inapplicable, and unresolved areas, including why. Report the actual files and rules examined. When there are no verified findings, give the scope and remaining gaps.

## Corpus provenance

The catalogs derive from OWASP Mobile Application Security Testing Guide revision `eecafaded7676668c97a999b657908ffa3a95836` in `/home/yo/Downloads/mastg`. The [file inventory](references/inventory.tsv) records every working-tree file with its digest and role, excluding Git internals. Symlink digests cover the link text. Use this inventory for provenance. Consult local best-practice source paths when a remediation warrants more detail. Test catalogs are extracted metadata and the bundled rule files are unchanged. Upstream content is attributed to the OWASP MASTG contributors under [CC BY-SA 4.0](references/MASTG-LICENSE.md).
