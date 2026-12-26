# Worked source-review examples

These examples illustrate evidence quality. Paths and line numbers below are fictional.

## Confirm a release logging defect

A search for Android Log.i finds a call in SessionReporter.kt:40. The format string alone cannot establish exposure. Follow the argument to RefreshResponse.refreshToken in AuthRepository.kt:83, then confirm release dependency injection binds AndroidLogger rather than RedactingLogger in ReleaseModule.kt:19. Check that logging survives release compilation. If it does, report that the release refresh flow records a reusable credential. Cite the producer, sink and binding and omit the credential itself. Assess impact using token scope, lifetime and who can read the sink. Remove the credential from the shared event schema and verify every release reporter receives only safe fields. Map to MASTG-TEST-0231.

## Dismiss a debug-only ATS exception

Dev-Info.plist allows arbitrary loads. The matching scheme's Release configuration selects Prod-Info.plist, which has no broad exception, and there is no overriding generated plist key. Dismiss the original release alert with those configuration references. Record the debug exception separately if development targets are in scope. If a distribution xcconfig is missing, leave release reachability unresolved. Even a confirmed effective broad exception establishes policy exposure; a claim that a secret travels over HTTP requires tracing the release URL and request. Map to MASTG-TEST-0322.

## Keep a backup observation open

The production Android manifest points to both legacy backup and Android 12+ data-extraction rules. A repository writes a sensitive document into the files directory. The legacy policy excludes that path, and the new cloud-backup section does too. The device-transfer section comes from a missing flavor resource. Record exactly which file and transfer mode remain unresolved. The static acceptance check is that the effective rules for every supported transfer mode cover the writer's actual relative path. Map to MASTG-TEST-0262.

## Trace a shared-code action across native boundaries

A Flutter settings screen requests a sensitive export on a named method channel. Locate the channel name and method dispatch on each platform. Trace the arguments to the native writer, classify the exported fields, and establish destination and recipient. Then inspect platform-specific alternate entry points calling the same writer. Report a platform-specific result when the two implementations differ. A missing plugin implementation is a named coverage gap.

## Report concisely

For a finding, include a title naming the affected behavior; target and variant; cited evidence from origin through operation; impact and its prerequisites; severity and confidence with reasons; applicable control; fix; and static closure check. For a dismissed alert, cite the decisive guard or effective setting. For an unresolved lead, name the missing file, value, or caller. Keep one ledger row per target and domain with the reviewed paths, test IDs, disposition, and coverage gaps. Scanner counts alone do not measure reviewed behavior.
