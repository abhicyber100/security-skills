# Security Skills

A collection of three [Agent Skills](https://agentskills.io/) for **authorized** security work: application/API/cloud penetration testing, OWASP WSTG web testing, and Android/iOS source-based security review (SAST).

Each skill is a self-contained folder with a `SKILL.md` file and bundled references, scripts, and rules. The skills follow the open Agent Skills standard, so they work with **Claude Code**, **OpenAI Codex**, **Google Antigravity**, and any tool-calling model through **OpenRouter**.

> **Authorized use only.** These skills are intended for engagements with signed scope/rules of engagement, in-scope bug bounty programs, CTFs, lab environments you own, and reviews of your own code. Always confirm authorization before testing a live target.

---

## Included Skills

| Skill | What it is | Best for |
| --- | --- | --- |
| [`pentest-playbooks`](pentest-playbooks/) | Offensive security field reference built on the complete OWASP Cheat Sheet Series (146 cheat sheets) plus 10 testing playbooks. | Finding, confirming, escalating, and fixing vulnerabilities across apps, APIs, cloud, infrastructure, AI/LLM, and more. |
| [`web-pentest-methodology`](web-pentest-methodology/) | Complete OWASP Web Security Testing Guide (WSTG): 134 test cases across 13 categories, distilled into 11 playbooks plus the full guide. | Planning and running a structured web/API pentest, writing a test plan, tracking WSTG coverage, and looking up specific `WSTG-*` test IDs. |
| [`mobile-sast`](mobile-sast/) | Source-based Android and iOS security review mapped to OWASP MASTG, with 135 test IDs, playbooks, helper scripts, and bundled Semgrep rules. | Mobile source review, release configuration audits, scanner triage, and fix verification. |

### 1. `pentest-playbooks`

A two-layer reference for authorized offensive security work:

- **Testing playbooks** (`references/playbooks/`) — how to find, confirm, and escalate each vulnerability class, with payloads, signals, tools, and common exploit chains.
- **OWASP cheat sheets** (`references/cheatsheets/`) — authoritative remediation content cited by the playbooks, so reports include the right fix.
- **Framework mappings** — OWASP Top 10 2021, OWASP Proactive Controls, ASVS, and MASVS mapping indexes.

**Coverage highlights**

- Injection: SQL/NoSQL/LDAP/XPath/command/template injection, XXE, deserialization, SSRF, request smuggling, host-header injection, prototype pollution
- Client-side: XSS (reflected/stored/DOM), CSRF, CORS, clickjacking, CSP, postMessage, DOM clobbering, XS-Leaks
- Identity & access: authentication, MFA, passkeys/WebAuthn, OAuth2, SAML, JWT, sessions, IDOR/BOLA, privilege escalation, mass assignment, multi-tenant isolation
- Business logic, race conditions, file upload, path traversal, HTTP headers, caching, open redirects
- API testing: REST, GraphQL, gRPC, WebSocket, webhooks
- Cloud & infrastructure: Docker, Kubernetes, serverless, IaC, CI/CD, GitHub Actions, cloud storage/metadata SSRF
- Crypto/TLS, key management, secrets, dependencies/supply chain
- AI/LLM/MCP/RAG prompt injection and agent security
- Language/framework-specific guidance: .NET, Java, PHP, Node, Django/DRF/FastAPI, Laravel, Symfony, Rails, React, Next.js, C/C++
- Mobile, IoT, automotive, drones, threat modeling, abuse cases, disclosure, payments, privacy

**Key features**

- Progressive disclosure: only `SKILL.md` loads first; playbooks and cheat sheets are read on demand.
- Routing table maps a symptom, technology, or vulnerability class directly to the right playbook.
- Works for testing, secure code review, payload selection, triage, reporting, and remediation.

### 2. `web-pentest-methodology`

The complete OWASP WSTG turned into an engagement-ready methodology:

- **11 phase playbooks** (`references/playbooks/`) with quick triage, objectives, test steps, real commands/payloads, finding signals, tools, and full-test pointers.
- **Complete WSTG document** (`references/document/`) with every test case in depth.
- **Coverage checklist** (`references/CHECKLIST.md` and `checklist.json`) to prove what was tested.
- **Index** (`references/INDEX.md`) of all 134 tests with their stable `WSTG-<CATEGORY>-<NN>` IDs.

**Categories covered:** `INFO`, `CONF`, `IDNT`, `ATHN`, `ATHZ`, `SESS`, `INJT`, `ERRH`, `CRYP`, `BUSL`, `CLNT`, `APIT`, `WASM`.

**Key features**

- Default engagement order: recon → configuration → identity/auth → authorization/session → injection → error/crypto → business logic → client-side → API/WASM → reporting.
- Look up any exact test ID (for example `WSTG-ATHZ-04` for IDOR) and get the test procedure and links.
- Checklists can be used as working notes to track tested, inapplicable, and unresolved items.
- Pairs naturally with `pentest-playbooks` (WSTG tells you how to *find and prove*; cheat sheets give the *fix*).

### 3. `mobile-sast`

A read-only source review workflow for Android and iOS applications:

- **Playbooks** for authentication, code quality, cryptography, network, platform, privacy, resilience, and storage.
- **MASTG-mapped test catalog** with 135 test IDs, decision cards, practices, and legacy mappings.
- **52 bundled Semgrep rules** for Android patterns (backup, WebView, biometrics, crypto, network security, deep links, exports, and more).
- **Worked triage examples** to calibrate findings, dismissals, and unresolved cases.

**Helper scripts (Python 3.9+, standard library only)**

```bash
# Show review cards for one test or a platform + domain
python3 scripts/review_plan.py --test 0250
python3 scripts/review_plan.py --platform ios --domain storage

# Generate a coverage checklist (all tests or filtered)
python3 scripts/review_plan.py --checklist --platform android --target productionRelease

# Extract declared policy from manifests/plists/entitlements
python3 scripts/config_facts.py /path/to/AndroidManifest.xml /path/to/network_security_config.xml
```

**Optional tools**

- [Semgrep](https://semgrep.dev/) for the bundled Android rules (example: `semgrep scan --metrics=off --disable-version-check --config references/rules/mastg-android-backup-manifest.yml /path/to/android/source`).
- `pyaxmlparser` for direct APK manifest inspection with `config_facts.py`.

**Supported review modes:** whole app, pull request/diff, scanner triage, and fix verification. Outputs prioritized findings with affected target, evidence chain, impact, severity, test ID, and remediation.

---

## Repository Structure

```text
security-skills/
├── README.md
├── LICENSE
├── examples/
│   └── openrouter_skill.py          # Minimal OpenRouter runner for these skills
├── pentest-playbooks/
│   ├── SKILL.md
│   └── references/
│       ├── playbooks/               # 10 testing playbooks
│       ├── cheatsheets/             # 146 OWASP cheat sheets
│       ├── assets/
│       ├── INDEX.md
│       └── Mapping_*.md             # Top 10, Proactive Controls, ASVS, MASVS
├── web-pentest-methodology/
│   ├── SKILL.md
│   └── references/
│       ├── playbooks/               # 11 phase playbooks
│       ├── document/                # Full OWASP WSTG
│       ├── CHECKLIST.md
│       ├── checklist.json
│       └── INDEX.md
└── mobile-sast/
    ├── SKILL.md
    ├── agents/
    ├── scripts/
    │   ├── config_facts.py
    │   └── review_plan.py
    └── references/
        ├── playbooks/               # 8 domain playbooks
        ├── rules/                   # Bundled Android Semgrep rules
        ├── triage.md
        ├── platform-review.md
        └── *.tsv                    # Test catalogs and mappings
```

---

## Requirements

- A tool that supports Agent Skills (or the OpenRouter example below).
- **Python 3.9+** for the `mobile-sast` helper scripts (standard library only).
- Optional: `semgrep`, `pyaxmlparser`.

## Get the Repository

```bash
git clone https://github.com/abhicyber100/security-skills.git ~/security-skills
```

The install steps below copy (or link) each skill folder into the folder your agent scans. Keep the whole folder — `SKILL.md` points to the `references/` and `scripts/` inside it.

---

## Run in Claude Code

Claude Code loads skills from:

- **User scope:** `~/.claude/skills/<skill-name>/SKILL.md`
- **Project scope:** `.claude/skills/<skill-name>/SKILL.md`

Install globally:

```bash
mkdir -p ~/.claude/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} ~/.claude/skills/
```

Or install for one project:

```bash
mkdir -p .claude/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} .claude/skills/
```

**Use it**

- Claude loads a skill automatically when your request matches its description, or you can invoke it explicitly with the slash command matching the skill name:

```text
/pentest-playbooks Review this Express API for IDOR, mass assignment, and JWT issues.
/web-pentest-methodology Create a WSTG test plan for https://staging.example.com (in scope).
/mobile-sast Review the android/ module for release configuration and WebView issues.
```

You can also just describe the task: *"Use mobile-sast to review this Android app's network security config."*

---

## Run in OpenAI Codex

Codex loads skills from:

- **User scope:** `~/.agents/skills/<skill-name>/SKILL.md`
- **Project scope:** `.agents/skills/<skill-name>/SKILL.md` (scanned from the working directory up to the repository root)
- Legacy `~/.codex/skills` and `.codex/skills` are still read by many versions, but `~/.agents/skills` is the current documented location.

Install globally:

```bash
mkdir -p ~/.agents/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} ~/.agents/skills/
```

Or install for one project:

```bash
mkdir -p .agents/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} .agents/skills/
```

Restart Codex if the skills do not appear immediately.

**Use it**

Reference the skill with `$name` or describe the task naturally:

```text
$pentest-playbooks Audit this Django app for authorization and injection bugs.
$web-pentest-methodology Give me the checks for WSTG-INJT-13 (HTTP request smuggling).
$mobile-sast Triage these mobile scanner alerts against this iOS project.
```

---

## Run in Google Antigravity

Antigravity (App, CLI `agy`, and IDE) loads skills from:

- **Workspace scope:** `<workspace>/.agents/skills/<skill-name>/SKILL.md`
- **Global scope (App + CLI + IDE):** `~/.gemini/config/skills/<skill-name>/SKILL.md`
- **Cross-tool global scope:** `~/.agents/skills/<skill-name>/SKILL.md`

Install globally for all Antigravity surfaces:

```bash
mkdir -p ~/.gemini/config/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} ~/.gemini/config/skills/
```

Or install into one workspace:

```bash
mkdir -p .agents/skills
cp -r ~/security-skills/{pentest-playbooks,web-pentest-methodology,mobile-sast} .agents/skills/
```

In the Antigravity CLI you can run `/skills` to list them and `/skills reload` after installing. Skills are loaded automatically when relevant, or invoked with `/<skill-name>`:

```text
/pentest-playbooks Find authentication and session flaws in this codebase.
/web-pentest-methodology Build a coverage checklist for this API assessment.
/mobile-sast Review the Android release build for exported components and storage issues.
```

---

## Run with OpenRouter

[OpenRouter](https://openrouter.ai/) is a unified API for many models. It does not run an agent or load skills by itself, so pick one of these approaches:

### Option A — Use an agent that supports skills, powered by OpenRouter

If your agent runtime (for example, an OpenRouter-compatible coding agent or the OpenRouter Agent SDK) supports Agent Skills, point it at the same three skill folders (or `~/.agents/skills/`) and select an OpenRouter model. The skill format is model-agnostic.

### Option B — Use the included OpenRouter runner

`examples/openrouter_skill.py` loads the selected `SKILL.md`, exposes file and command tools to the model, and lets it read the bundled references/scripts on demand. It uses only the Python standard library and the OpenRouter Chat Completions API.

```bash
export OPENROUTER_API_KEY="sk-or-v1-..."
python3 ~/security-skills/examples/openrouter_skill.py \
  --skill web-pentest-methodology \
  --model anthropic/claude-sonnet-4.5 \
  --prompt "Give me a test plan for WSTG-ATHZ and the first checks for IDOR on our in-scope staging API."
```

- `--skill` is one of `pentest-playbooks`, `web-pentest-methodology`, or `mobile-sast`.
- `--model` accepts any OpenRouter model ID (default: `openrouter/auto`).
- `--repo` defaults to the repository containing the script, so relative references resolve correctly.
- The model gets `read_file`, `list_directory`, and `run_command` tools so it can open referenced files and run the `mobile-sast` helper scripts. Review the tool policy before pointing it at a real target.

### Option C — Call the OpenRouter API directly

Send the chosen `SKILL.md` as part of your system prompt, and give the model a way to read files from the skill directory (or include the specific playbook it needs):

```python
import os, requests

skill = open("~/security-skills/pentest-playbooks/SKILL.md").read()
resp = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"},
    json={
        "model": "openrouter/auto",
        "messages": [
            {"role": "system", "content": f"Follow this skill.\n\n{skill}"},
            {"role": "user", "content": "Map this Flask app's attack surface and prioritize tests."},
        ],
    },
)
print(resp.json()["choices"][0]["message"]["content"])
```

For an on-demand loader (description-first, `SKILL.md` only when needed), OpenRouter documents a Skills Loader pattern for its Agent SDK: <https://openrouter.ai/docs/agent-sdk/call-model/examples/skills-loader>.

---

## Example Prompts

```text
# pentest-playbooks
Use pentest-playbooks to review this Next.js app for SSRF, CSP gaps, and IDOR.
Use pentest-playbooks to pick payloads for a blind NoSQL injection in a JSON login endpoint.
Use pentest-playbooks to map these findings to OWASP ASVS and write remediation.

# web-pentest-methodology
/web-pentest-methodology Give me a full engagement plan and coverage checklist for this bug bounty scope.
/web-pentest-methodology Explain WSTG-SESS-03 and how to test it safely.

# mobile-sast
Use mobile-sast to review the Android productionRelease variant for backup, deep link, and WebView issues.
Use mobile-sast to triage these Semgrep findings and separate real bugs from false positives.
Use mobile-sast to verify whether this fix closes the hardcoded-key finding.
```

---

## Attribution & License

These skills include content derived from open OWASP and MASTG sources:

- **OWASP Cheat Sheet Series** — CC BY-SA 4.0 / CC0; see `pentest-playbooks/references/` and `pentest-playbooks/SKILL.md`.
- **OWASP Web Security Testing Guide (WSTG)** — CC BY-SA 4.0; see `web-pentest-methodology/references/document/` and `web-pentest-methodology/SKILL.md`.
- **OWASP Mobile Application Security Testing Guide (MASTG)** — CC BY-SA 4.0; see `mobile-sast/references/MASTG-LICENSE.md` and `mobile-sast/SKILL.md`.

The repository is provided under **CC BY-SA 4.0**. See [`LICENSE`](LICENSE) for details.
