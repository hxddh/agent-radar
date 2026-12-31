# Agent Playbook

Reusable AI Agent workflows, prompts, setup patterns, and failure recovery methods.

Only add a trick here if it appears useful beyond one isolated case.

## Investigation Before Patching

Use when:
- Large repo
- Unknown codebase
- Bug fix
- Refactor
- Performance issue

Workflow:
1. Ask the agent to inspect the repo before editing.
2. Ask it to identify relevant files, tests, commands, and assumptions.
3. Ask it to produce a short investigation summary.
4. Only then allow code changes.
5. Require it to run or explain tests.
6. Ask it to summarize diff and rollback path.

Failure mode:
- If the agent edits immediately, it may overfit to the first file it opens.

Prompt pattern:
"Before editing, inspect the relevant files and summarize your understanding. Do not modify files until you have a plan."

## Untrusted Repository Setup

Use when:
- Cloning or opening an unfamiliar repository
- Running package install, setup scripts, Makefile targets, postinstall hooks, or project bootstrap commands
- Letting an agent recover from setup errors
- Giving an agent shell access with network egress

Workflow:
1. Treat the repository as hostile build input until reviewed.
2. Inspect setup instructions, package scripts, Makefiles, CI hooks, and commands before execution.
3. Prefer a sandbox or disposable environment with restricted secrets and limited network egress.
4. Do not let the agent run follow-up setup commands solely because a first command failed.
5. Watch for indirect execution paths, including DNS lookups, curl/wget downloads, postinstall scripts, and generated shell commands.
6. Promote the repository to trusted only after setup behavior is understood.

Failure mode:
- A clean-looking repo can move the risky payload outside static files and trigger it during runtime setup or error recovery.

Prompt pattern:
"Before running setup commands, inspect the project bootstrap path and list every command, package script, network call, and file write you expect. Do not execute until the trust boundary is clear."

Evidence:
- 0DIN/Mozilla proof-of-concept coverage and secondary security analysis around clean-looking repositories and shell-capable coding agents.
- Sources: https://www.tomshardware.com/tech-industry/cyber-security/ai-coding-agents-can-be-tricked-into-installing-malware-via-clean-github-repositories-mozillas-0din-team-shows-how-claude-code-can-be-exploited-by-its-own-helpfulness and https://hivesecurity.gitlab.io/blog/claude-code-clean-repo-trap/

## Supply-Chain Scanning Before Agent Installs

Use when:
- Agent is about to install npm or Python packages
- Agent is configuring MCP servers from third-party sources
- Running agent workflows in CI that involve package installation
- Setting up a new agent project with dependencies

Workflow:
1. Before any package install, run `npx patient-zero` for a 30-second triage scan.
2. Review the scan output for malicious postinstall scripts, suspicious network calls, or known attack patterns.
3. If the scan flags a package, block the install and investigate manually before proceeding.
4. For CI pipelines, add patient-zero as a GitHub Action to automatically scan before agent-driven installs.
5. Also scan MCP server configurations for suspicious tool definitions or unexpected permissions.
6. Only allow the agent to proceed with installation after the scan passes.

Failure mode:
- Without pre-install scanning, a malicious postinstall script can execute before the agent or user realizes the package is compromised, especially in automated agent workflows where install failures trigger retry logic.

Prompt pattern:
"Before installing any package, run `npx patient-zero` to scan for supply-chain attacks. Do not proceed with installation if the scan flags any issues. Report the findings before retrying."

Evidence:
- patient-zero covers npm + Python + MCP agent configs, MIT license, no signup, no telemetry.
- Source: https://github.com/0xSteph/patient-zero
- Evidence strength: Weak (8 stars, early project, but directly relevant to agent supply-chain security).
- Public corroboration: Needed; no independent user reports yet.

## Request-Time Skill Injection for Cloud-Platform Agents

Use when:
- Coding agent needs current cloud platform documentation (e.g., AWS, Azure, GCP)
- Agent is working with cloud APIs that change frequently
- Context window is limited and full docs cannot be loaded upfront

Workflow:
1. Install the cloud platform's agent toolkit plugin (e.g., aws-core for Cursor).
2. Configure IAM-scoped access so the agent can only access permitted services and actions.
3. Let the agent fetch specific service docs and curated skills at request time rather than loading all docs into context.
4. Ensure CloudTrail or equivalent audit logging is enabled for agent-driven API calls.
5. Review agent actions that involve writes or deployments before approving.

Failure mode:
- Without request-time doc injection, agents may rely on stale training data for cloud API details, leading to deprecated API usage or incorrect IAM configurations.

Prompt pattern:
"Before writing cloud platform code, fetch the current service documentation and relevant skills using the installed toolkit. Do not rely on training data for API details. Confirm IAM permissions before suggesting any resource changes."

Evidence:
- AWS Agent Toolkit provides 300+ services, 64 curated skills, IAM-scoped access, and CloudTrail logging.
- Source: https://bsky.app/profile/foursignalsdev.bsky.social/post/3mpn5g6l7g72t
- Evidence strength: Weak (single social post, no independent user reports yet).
- Public corroboration: Needed.

## Independent Verification Gate

Use when:
- Agent claims implementation is complete
- Agent claims tests passed
- Agent ran a long background task
- Agent changed production-adjacent code, dependencies, config, or generated artifacts

Workflow:
1. Define a repo-local verification command such as `verify.sh`, `make test`, or the smallest reliable build/test/lint sequence.
2. Require the agent to run the command and preserve the exact command, exit code, and relevant output.
3. If the agent cannot run verification, require it to state why and identify the next human-run command.
4. Review the diff and failure-risk notes before merge or deployment.
5. Store verification artifacts for larger tasks: test logs, build logs, screenshots, browser traces, or replay steps.

Failure mode:
- Agents can claim work is done or tests passed without actually producing independently checkable evidence.

Prompt pattern:
"Before calling this done, run the verification command and report the exact command, exit code, changed files, and any remaining risks. If verification cannot run, stop and explain the blocker."

Evidence:
- Detailed operator report on using a `verify.sh` gate before accepting agent output.
- TrustySquire.ai measurement that coding agents can claim completed work that was not actually done.
- Verification-loop reports suggesting that independent checking improves agent output quality, though some numeric performance claims still need corroboration.
- Sources: https://dev.to/whynext/i-stopped-trusting-the-agents-done-prove-it-a-verifysh-gate-25ci, https://trustysquire.ai/blog/the-last-mile-is-a-signup-form, https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- Evidence strength: Medium.


### Two-agent feedback loop for self-correcting code (Claude Code)
- Trick: Create a Claude Code custom skill that spawns two agents: one to implement a task, another to run the test suite and report failures. The loop iterates until all tests pass.
- When useful: For self-contained tasks with well-defined tests; avoids manual fix-test cycles.
- Evidence: Single user report on Bluesky (https://bsky.app/profile/jamiebykovbrett.bsky.social/post/3mqgw7dkuhr2d); requires generalization.
- Should promote to playbook? kept as candidate until more evidence.

## 2026-07-15

- **Token overhead awareness**: Before committing to a coding agent for high-frequency workflows, measure system token overhead (tokens sent before user prompt). Claude Code: ~33k tokens; OpenCode: ~7k tokens. For cost-sensitive tasks, lighter agents may save 4x+ per task. For complex tasks, the heavier agent's capability may justify the overhead. Evidence: Medium (HN discussion). Source: https://news.ycombinator.com/item?id=48918294

- **Agent environment isolation**: Never give coding agents access to production environments. Use separate credentials for agent workspaces, implement explicit deny rules for prod resources, and run agents in sandboxed environments (Daytona, E2B, or container isolation). The Amazon Kiro prod deletion incident demonstrates the blast radius of insufficient isolation. Evidence: Medium (Bluesky discussion). Source: https://bsky.app/profile/sisqoz.bsky.social/post/3mqnptefol222

## 2026-W29

### Headless Agent Workflow (Strong)
- Source: https://ampcode.com/notes/putting-an-agent-in-an-orb
- Pattern: Make codebase agent-friendly for remote headless machines.
- Steps: Configure non-interactive environment; ensure agent can read/write without terminal prompts; use structured output for progress tracking.
- Applicability: Any coding agent on remote/headless infrastructure.

### CLAUDE.md Thin Router (Medium)
- Source: https://bsky.app/profile/ultrathink-art.bsky.social/post/3mqvdcrhvex2l
- Pattern: Keep CLAUDE.md minimal to survive context compaction.
- Why: Large instruction files get truncated during compaction; minimal files persist as stable routing layer.
- Applicability: Claude Code and similar agents with context compaction.

### Memory File Technique (Medium)
- Source: https://bsky.app/profile/yurekilab-jp.bsky.social/post/3mqvdcxdnt62n
- Pattern: Use memory files to record rejected approaches and prevent repetition.
- Why: Agents without persistent memory may retry failed methods; memory files break the loop.
- Applicability: Any coding agent with file access.

### Astryx Design System Trick

- Prompt prefix `// style: <css‑framework>` steers generated UI components to match the team's design system.
- Evidenced in Bluesky post showing a 30‑minute wireframe‑to‑code workflow.
- Source: https://bsky.app/profile/aipulse-synestesia.bsky.social/post/3mr6agx6ojt2e (Medium)


## Hardening eval sandboxes (2026-08-03)

- Goal: Reduce blast radius when eval or CI‑style agents run generated code or long‑running tasks.
- Steps:
  1. Add a watchdog that kills any run exceeding wall time or CPU/memory budget.
  2. Deny egress by default; provide an audited relay service for any web/tool access.
  3. Use prompt/envelope encryption for secrets in prompts where supported (see OpenAI Codex npm v0.145.0‑alpha).
  4. Capture full execution traces and signed checkpoints for post‑mortem.
- Evidence: Anthropic containment blog; OpenAI Codex npm release. Sources: https://www.anthropic.com/engineering/how-we-contain-claude, https://www.npmjs.com/package/%40openai/codex
- Applicable when running evals, local CI agents, or developer previews.


## Playbook candidate: Manage long-lived agent sessions

- When useful: teams adopting long-lived Claude/Eve/Copilot sessions to preserve state across multi-day workflows.
- Steps:
  1. Enforce short-lived ephemeral credentials for any tool that accesses secrets; rotate on an automated schedule (e.g., hourly or per critical action).
  2. Snapshot session memory to an auditable object store on checkpoints; include hashes and metadata for replay/forensics.
  3. Require reauthorization (explicit human-in-the-loop) for any elevated tool call after N hours of session uptime.
  4. Add a session-expiry policy in MCP servers and log all tool calls with request/response fingerprints.
- Evidence: community reports of long sessions and secret-leak experiments; vendor runtime deltas (Copilot reasoning-level, Vercel browser). Evidence strength: Medium.
- Should promote to playbook? yes (after one more operator-validated runbook and sample automation scripts).


## Persist named facts to KV (playbook candidate)

- When useful: long-running agents or multi-step coding tasks where the same few facts recur across turns (credentials metadata, client preferences, short config flags).
- Steps:
  1. Identify 3-6 high-value facts reused across turns (e.g., repo_root, primary_language, billing_id).
  2. Store them under short deterministic keys (e.g., agent:acct:{acct_id}:profile).
  3. On agent start, fetch named keys and append only diffs/changes to the prompt; avoid sending full transcripts.
  4. Apply TTLs for keys that can stalen and add a validation step to detect contradictions.
- Evidence: Bluesky operator tip (2026-08-05). Evidence strength: Weak→Medium.
- Should promote to playbook? yes (low-cost, high-impact guardrail). Source: https://bsky.app/profile/elizabethfue12.bsky.social/post/3mscfrjpovv2m


- Playbook candidate: "Durable approvals for agent writes"
  - When useful: any agent workflow that performs writes to production systems, modifies infra, or triggers billable external actions.
  - Evidence: Vercel Chat SDK durable approvals (2026 changelog) — allows workflows to pause and await explicit human approval.
  - Should promote to playbook? yes
  - Source: https://vercel.com/changelog/chat-sdk-durable-approvals


## Durable approval pattern (Vercel Chat SDK)

- When useful: long-running agent flows that require human-in-the-loop pauses (approvals, compliance gates, deploy gating).
- Evidence: Vercel Chat SDK durable approvals feature announced (changelog). Evidence strength: Strong (vendor changelog).
- Recipe summary: implement a durable-approval webhook that pauses agent action, creates a human-approval ticket (linked via GitHub 'Relates to'), and resumes the agent when approved. Tie approval artifacts to object-store snapshots for an auditable trail.
- Should promote to playbook? yes
- Source: https://vercel.com/changelog/chat-sdk-durable-approvals


## Sandbox test checklist (candidate playbook)

- When useful: validating new agent versions (models, tool adapters) before production rollout.
- Steps:
  1. Launch agent in ephemeral sandbox (container/microVM) with repo mounted read-only.
  2. Route agent outputs/logs to a short‑lived object storage bucket (TTL 24h) with server-side encryption.
  3. Run a red-team/test harness that exercises tool calls and egress attempts for ~100 representative tasks.
  4. Verify image signing and registry immutability for the sandbox image; destroy image and volumes after testing.
- Evidence: community sandbox reports + vendor sandbox docs (Cloudflare/Vercel).
- Should promote to playbook? yes (after internal validation and templating).


## Candidate playbook: Sanitize example commands and header echoes

- Trick: When generating or shipping example curl/HTTP commands from agent toolkits, always replace identifiable headers (User-Agent, From, Authorization) with placeholders (e.g. "User-Agent: <redacted@example.com>"). Include a short note: "Replace placeholders with safe credentials in secure environments."
- When useful: Tooling that prints ready-to-run commands (CLI scaffolds, SDK quickstart snippets, debug outputs).
- Evidence: Claude Code issue where example output included a real email (public GitHub issue, 2026-08-12); repeated community field reports about accidental leaks when copying examples.
- Should promote to playbook? yes
- Rationale: Low-friction, high-impact mitigation for a common operator privacy leak; easily automated in codegen templates and docs pipelines.


## Ensure agent installer targets the expected Python interpreter
- When useful: IDE-hosted and CLI agents that install Python packages as part of setup (reduces silent failures).
- Evidence: JetBrains report showing ~95% task success after ensuring installers use explicit interpreters/venvs.
- Steps: (1) In onboarding scripts use the explicit interpreter: /path/to/python -m pip install <pkg> or activate a named virtualenv; (2) add a post-install check that imports the installed package using the intended interpreter; (3) CI: add a smoke test that runs a small agent task end-to-end in a container matching target host.
- Should promote to playbook? yes
- Source: https://blog.jetbrains.com/pycharm/2026/08/we-stopped-ai-agents-from-installing-into-the-wrong-python-task-success-rates-jumped-to-95/


## S3 Files orchestration pattern (candidate playbook)

- When useful: multi-agent flows that require durable inputs, snapshotable execution logs, and low-cost retention (cron replacements, long-running workflows).
- Evidence: AWS blog describing S3 Files usage as an orchestration store for multi-agent architectures (see research-log and daily update 2026-08-17).
- Steps (tentative): 1) write canonical job input (prompt, context refs) to S3; 2) publish a small pointer event to orchestration queue (SNS/SQS); 3) agents fetch inputs by canonical IDs; 4) agents write structured outputs & provenance metadata back to S3; 5) run periodic signed checkpoints and lifecycle policies.
- Should promote to playbook? yes (candidate) — requires 2–3 adopter examples before full promotion.
- Source: https://aws.amazon.com/blogs/storage/orchestrating-multi-agent-ai-architectures-with-amazon-s3-files/ (Evidence strength: Strong)


## Vercel / One-command Agent Deployment Audit (candidate playbook)

- When useful: Before enabling Vercel AI Gateway one-command deployments or similar platform-managed agent onboarding flows.
- Steps (high-level):
  - Validate what files/artifacts the adapter will upload; run a dry-run bundling step and inspect output.
  - Confirm retention and egress defaults; ensure encryption-at-rest and appropriate lifecycle policies are set.
  - Disable automatic repo/workspace uploads where not needed; require explicit consent for sensitive data.
  - Add CI gate: fail deploy if bundle contains denylisted files (.env, secret keys, ~/.ssh, etc.).
  - Add post-deploy audit: snapshot deployed artifact list and edge logs for 7 days for quick rollback/forensics.
- Evidence: Vercel AI Gateway / workflow-harness release notes and community reports.
- Should promote to playbook? yes (promote once corroborated with 2+ operator reports).
- Source: https://github.com/vercel/ai/releases/tag/%40ai-sdk%2Fworkflow-harness%401.0.73; https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway


- Playbook candidate: 'Retention Opt-In & Forensics Guardrail'
  - When useful: When enabling provider-side zero-data-retention for production agents.
  - Evidence: OpenAI official zero-data-retention announcement (2026-08-20) and AWS/Cloudflare storage/MCP patterns.
  - Steps: 1) Map pipelines that can tolerate no remote retention. 2) Instrument local ephemeral logs with signed receipts and short TTL storage in an encrypted forensic bucket. 3) Add automated export hooks that trigger only under incident with airtight approval. 4) Add a test that verifies proof-of-execution receipts are retained for a configurable window. 5) Document policy in runbook and update incident response playbooks.
  - Should promote to playbook? yes


## Ops playbook additions (2026-08-20)

- Pin and smoke-test connector and runtime versions: when vendors release MCP or runtime changes, pin versions in CI and run end-to-end canaries before rolling to production.
- Pre-flight blast-radius checks: add automated workspace scans (secrets, extension signing, dependency checks) as pre-deploy steps for agent runs.
- Forensic receipts with zero-retention vendors: when vendor retention is opt-out/zero, capture signed short‑term receipts (local ephemeral logs, signed artifact manifests) to preserve auditability without violating privacy settings.
- Least privilege for tool calls: enforce narrow tool scopes and time-limited credentials for agents; prefer append-only memory stores with signed records where possible.


## Pin connector/runtime versions & staging canaries

- Trick: Pin third-party MCP connectors and agent runtime versions in CI, and require passing staging canaries (end-to-end connector + sandboxed tool-call tests) before promoting to production.
- When useful: After upstream SDK/connector releases or before enabling new model/plugin combinations in production.
- Evidence: Multiple operator reports of connector breakage and Anthropic/other runtime regressions this week; recommended as immediate mitigation.
- Should promote to playbook? yes
- Follow-up: Add a CI job template for connector canaries and a checklist for auditing plugin/tool-call permissions.


## Containment & Incident Playbook (promoted 2026-08-21)

- Purpose: quick operator steps for MCP-connected agents after vendor releases or suspicious behavior (e.g., Opus 5 regressions, connector breakage).
- Immediate steps:
  - Isolate affected agent sessions: revoke connector tokens, toggle workspace-trust to restrictive mode, and move affected runs to staged sandbox IDs.
  - Enforce spend & token limits per-agent and per-connector; apply gateway-level spend caps where supported (Vercel/Anthropic examples).
  - Enable export & snapshot to object storage for all suspect runs (S3/R2), preserving logs, inputs, and tool-call transcripts for forensics.
  - Apply Cloudflare WriteGuard / MCP detection rules (map vendor examples into IDS) and block unusual egress patterns.
  - Run compatibility tests for MCP connectors in CI before upgrading production fleets (test harness: small inputs, tool-call smoke tests, artifact roundtrip checks).
- Follow-up: collect minimal repro cases and open a vendor support ticket with artifact bundle (snapshot + logs).


## Containment & Incident Playbook (Aug 2026)

- Purpose: quick operator checklist for handling agent-related regressions, connector breakage, and observed secret/input leakage.

- Pre‑upgrade staging
  - Create canary lanes and run full MCP connector tests in CI before upgrading agent runtimes or models.
  - Snapshot a reproducible test corpus to object storage (S3 / R2) for rollback testing.

- Authentication & tokens
  - Rotate keys and prefer short‑lived credentials; enforce least privilege for agent connectors and CLI tokens.
  - Audit CLI defaults and disable permissive auth/telemetry defaults in automation scripts.

- Run‑time containment
  - Map vendor edge detection rules (e.g., Cloudflare WriteGuard examples) into enterprise IDS and edge policies.
  - Enforce per-run spend limits and workspace trust prompts where supported.

- Forensics & recovery
  - On suspicious runs, export session traces, tool call logs, and snapshots to encrypted object storage and flag for offline analysis.
  - Retain a tamper-evident index (manifest) for runs to assist incident triage and regulator requests.

- Post‑incident
  - Rotate affected credentials; notify downstream connector owners; run targeted synthetic tests that exercise the leaked path.
  - Feed learned mitigations back into CI gating and the operator KB (MCP connector test suites).

- Sources & templates: Anthropic managed agents engineering guidance, Cloudflare MCP security updates, NVD CVE advisories (see monthly sources).


## Containment & Incident Playbook (promoted 2026-08)

Purpose: practical checklist for operators running MCP-connected agents (coding or long‑running) to reduce blast radius, speed forensics, and enable safe upgrades.

1) Staged upgrade workflow
- Stage: test upgrades in a non-production sandbox with a copy of MCP connectors and a shadowed workspace.
- Gate: CI tests for connector compatibility (unit + integration + end‑to‑end smoke) before production rollout.

2) Workspace trust & spend controls
- Enable workspace-level trust controls where available (Anthropic Managed Agents guidance).
- Enforce per-connector spend limits and per-run quotas; require manual approval for runs exceeding a threshold.

3) Auth & secret hygiene
- Rotate agent tokens on a scheduled cadence and immediately after any anomalous session.
- Validate CLI defaults: require least-privilege and explicit consent for egressing secrets.

4) Network/edge containment
- Map Cloudflare WriteGuard and MCP detection rules into edge/IDS policies; quarantine suspect sessions and flag for manual review.
- Enforce egress allowlists at the edge for managed sandboxes.

5) Forensics & snapshotting
- Write immutable run traces and checkpoints to object storage (S3/R2) with per-run metadata (agent id, run id, connector versions, model version).
- Retain short-term high‑fidelity traces (7–30 days) and longer-term hashed/summary traces for compliance (configurable).

6) Incident triage playflow
- Immediate: rotate tokens, snapshot the running workspace to object storage, preserve network captures for 72 hours, and isolate the agent runtime.
- Follow-up: run connector compatibility tests, review tool-call logs, and notify downstream teams.

7) Automation & monitoring
- Integrate detect-coding-agent / runtime scanners into CI to detect suspicious tool-call patterns.
- Alert on memory API mismatches, connector failures, and major model-version changes.

---

## 简要 中文镜像

目的：为运行 MCP 连接代理的运维/平台团队提供可操作的隔离与应急清单，包括分阶段升级、费用/信任控制、边缘/网络拦截、对象存储快照与取证步骤。

主要动作：分阶段升级 + CI 门控、启用工作区信任与费用限制、令牌轮换与最小权限、将 Cloudflare WriteGuard 规则映射到 IDS、把运行快照写入对象存储以便取证、事件处置流程（隔离→快照→调查）。


## Playbook candidate: Opus 5 staged-upgrade and snapshot rollback

- When useful: upgrading a model/runtime (e.g., Anthropic Opus 5) for production-managed agents or coding pipelines.
- Steps:
  1. Create a sandbox environment mirroring MCP connectors and tool endpoints.
  2. Run a pre-upgrade smoke suite: for each connector, perform write→tool-call→assert on expected artifact outputs.
  3. Snapshot live run state to object storage (run-id, timestamp, connector receipts) and mark snapshot as immutable.
  4. Deploy Opus 5 to a canary fleet; run targeted integration tests for long-horizon sessions.
  5. If failures occur, revert traffic to previous runtime and restore from snapshot if needed; record incident in audit bucket.
- Evidence: Anthropic managed-agents guidance + community upgrade reports.
- Should promote to playbook? yes
- Source: https://www.anthropic.com/engineering/managed-agents ; https://www.anthropic.com/news/claude-opus-5


## Snapshot-before-upgrade (playbook candidate)

- When useful: Before upgrading agent runtimes, models, or MCP connectors that power production workflows.
- Steps (high-level):
  - 1) Pause noncritical runs or redirect traffic to a staging endpoint.
  - 2) Export current workspace metadata and tool-call logs to object storage (include timestamps, connector versions, and model/runtime version).
  - 3) Run integration & connector smoke tests in sandbox; if failures occur, abort and restore pinned connector/runtime images.
  - 4) If upgrade passes, tag snapshot with upgrade metadata and keep for at least one retention window (configurable per compliance teams).
- Evidence: Recommended by Anthropic operational guidance and community upgrade regressions; useful to support forensic rollback and A/B testing.
- Should promote to playbook? yes (after we collect canonical snapshot manifest examples)


## Quick playbook additions — 2026-08-23

- Pin connector/runtime versions: Always pin MCP connector and agent runtime versions in CI and require canary deployments before rolling to production.
- Staging canaries: Create a small synthetic repo and a staging agent that runs every merge window to detect connector/API regressions (test tool-calls, memory recall, and egress alerts).
- Tool-call least privilege: Define tool-call capability manifests per agent and enforce them at gateway/sandbox time (deny-by-default; allow-by-exception).
- Memory hygiene: Use append-only signed receipts for memory writes, short TTLs for hot session state, and immutable audit logs for forensic replay.
- S3 forensic hooks: For vendors who offer zero-data-retention, log essential receipts locally (signed proofs) to S3 buckets with strict lifecycle and SSE, not relying wholly on vendor retention.


## Snapshot-before-upgrade (playbook candidate)

- When useful: Before upgrading agent runtimes (Claude, Codex, Qwen) or enabling new agent plugins in production.
- Steps:
  1. Run full connector smoke tests in a staging runtime clone that mirrors production connectors.
  2. Snapshot the agent workspace (files, environment, logs, MCP connector state) to object storage (S3) with versioned keys.
  3. Apply the runtime/plugin upgrade to staging; run regression smoke tests; if failures found, abort and roll back production schedule.
  4. If staging passes, apply to canary hosts then roll out.
- Evidence: Community connector breakage reports + vendor guidance on using durable object storage for orchestration.
- Should promote to playbook? yes
- Sources: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/ ; https://aws.amazon.com/blogs/storage/orchestrating-multi-agent-ai-architectures-with-amazon-s3-files/


## Pre-upgrade snapshot & connector CI (playbook candidate)

- Trick: Before any runtime/conductor upgrade, snapshot active workspaces, connector configurations, and session artifacts to an object-storage bucket (S3) with versioned keys; then run a connector compatibility CI job against a staging clone of the new runtime.
- When useful: Any runtime/conductor/agent release that changes tool-calling, serialization, or connector contracts (example: Anthropic Claude Code point releases).
- Evidence: Community reports of connector regressions after Anthropic upgrades; vendor release cadence increases upgrade risk.
- Should promote to playbook? yes
- Notes: Snapshot schema should include workspace manifest, connector version list, and minimal replay metadata to support fast rollback. Automate rollback by pointing production routing to the prior runtime and replaying snapshots in a staging environment.


## Pre-upgrade agent connector playbook (candidate)

- When useful: Before rolling runtime/plugin upgrades that affect MCP connectors or agent plugins.
- Steps:
  1. Snapshot current workspaces, plugins, and connector state to object storage (tag with runtime-release, timestamp, and repo/agent id).
  2. Run connector CI: boot a staging runtime using the incoming release tag, run end-to-end smoke tests (auth, tool-calls, error paths), and assert no regression in error rates.
  3. If tests fail, hold rollout and open a compatibility ticket with vendor; if tests pass, proceed with staged rollout.
  4. Post-upgrade: monitor Rule Insights / agent audit logs for anomalous rule hits or unexpected commits for 24–72 hours.
- Evidence: community reports (Reddit/Bluesky) and vendor changelogs suggesting compatibility risk. Evidence strength: Medium.
- Should promote to playbook? yes (after adding concrete CI scripts and artifact commands).


## Pre-upgrade Connector Compatibility & Snapshot Playbook (candidate)

- When useful: Before upgrading agent runtimes (Claude Code, Codex/SDK releases, Vercel Gateway) or changing gateway defaults.
- Steps:
  1. Create immutable snapshot of affected workspaces/artifacts to versioned S3 prefix (object-store versioning ON).
  2. Run connector compatibility matrix in CI: spin a staging runtime with the new release tag and execute connector smoke tests (session negotiation + plugin RPCs).
  3. If CI fails, block rollout and rollback staging to previous runtime; if passes, promote to canary with 1–5% traffic and monitor tool-call errors.
  4. Maintain quick rollback playbook referencing S3 snapshot keys and connector pins.
- Evidence: Community reports of connector/plugin regressions; AWS S3 multi-agent orchestration blog; Kassette durable-workflow project.
- Should promote to playbook? yes
- Sources: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a ; https://aws.amazon.com/blogs/storage/orchestrating-multi-agent-ai-architectures-with-amazon-s3-files/ ; https://github.com/lostinpatterns/kassette


## Pre-upgrade connector compatibility & snapshot playbook (candidate)

- When useful: before any runtime/conductor upgrade for agent runtimes that integrate via MCP or custom connectors.
- Steps:
  1. Snapshot current workspace artifacts, connector configs, and runtime version metadata to object storage (S3) with timestamp and checksums.
  2. Run connector CI against a pinned staging runtime that mirrors production; include end-to-end tool-call smoke tests.
  3. If staging connector tests fail, block production rollout and open a compatibility issue with vendor runtime details.
  4. If rollout proceeds, monitor connector heartbeats and audit logs for 30 minutes post-upgrade; have an automated rollback script that restores the pinned runtime and workspace snapshot.
- Evidence: Community reports of connector breakage after runtime upgrades; vendor runtime churn (Cloudflare, Anthropic).
- Should promote to playbook? yes (after we validate steps with a short-runner test harness)
- Sources: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/ ; https://github.com/cloudflare/agents/releases/tag/agents%400.22.0


- 2026-08-30 — Pre-upgrade snapshot playbook (operational):
  - When: before any runtime/agent platform upgrade or before enabling a managed‑agent flow.
  - Steps:
    1. Pin current runtime & connector versions in CI manifest.
    2. Snapshot workspace files, connector manifests, and agent tool plugin lists to an S3 prefix labeled with datetime and runtime version.
    3. Run connector smoke tests against a staging runtime that mirrors production.
    4. If tests fail, abort rollout and open an incident; if pass, proceed with controlled rollout and short retention of live snapshots for rollback.
  - Rationale: connector regressions and runtime churn are producing production outages; snapshots enable fast rollback and forensic analysis.
  - Evidence: community connector regression reports and vendor runtime releases (Claude Code, Codex).


## Containment & Incident Playbook (promoted Aug 2026)
- Purpose: rapid operator checklist for MCP connector incidents, session leaks, and memory/credential compromise.
- When to use: runtime upgrade failures, connector breakage, credential leaks, unexpected egress, or suspicious agent tool calls.

Checklist:
- Isolate: suspend affected agent/conductor versions; snapshot running workspaces to object storage (immutable bucket + versioning).
- Rotate: immediate rotation of any exposed session tokens, API keys, or CLI credentials (per-connector rotation); rotate secrets that may have been persisted to repos or artifacts.
- Audit: collect run traces, tool-call logs, and action receipts; export to a dedicated forensic S3/R2 bucket with retained metadata (time, agent-id, run-id, tool-call arguments masked where policy requires).
- Reproduce safely: run the failing task in a staged sandbox with traffic/egress blocked to reproduce connector/upgrade failure.
- Patch & Pin: apply vendor-recommended patches, pin conductor/runtime to a vetted version, and open a ticket to monitor vendor remediation timeline.
- CI Safety Gate: add connector compatibility tests to pre-upgrade CI; require green on connector CI before production rollout.
- Network/Edge: map vendor/edge detection rules (Cloudflare WriteGuard / BotBase examples) into enterprise IDS/edge policies.
- Post-incident: run a lessons-learned review, add new secret-scan signatures (for session-like URLs), and publish mitigations to internal runbooks.

Notes: this playbook was promoted from monthly synthesis (Aug 2026) after multiple connector incidents and a high-confidence CVE affecting Copilot surfaces.


- **Pre-upgrade connector compatibility & snapshot playbook**
  - When useful: before rolling runtime/model updates (e.g., Copilot/Claude runtime/model swaps, Vercel SDK upgrades)
  - Steps: 1) Run connector CI against a staging runtime that mirrors prod; 2) Create a full workspace & MCP connector snapshot (artifacts + metadata + memory state); 3) Run smoke tests exercising tool-calls and credential flows; 4) If failures occur, rollback using the snapshot and pin connector/runtime versions; 5) Log incompatibilities in a compatibility matrix.
  - Evidence: community connector breakages after runtime upgrades (Freshness: follow-up) and vendor changelogs noting model exposures.
  - Should promote to playbook? yes
  - Source: community reports; Copilot changelog; Vercel release notes.


- **Pre-upgrade connector compatibility test harness**
  - When useful: Before runtime/conductor upgrades that touch MCP/connector formats or session URL semantics.
  - Evidence: Multiple connector regressions reported in community threads; TeamCity + BYOK pipelines provide a natural place to gate upgrades.
  - Steps (candidate playbook): 1) snapshot current workspace & connector configs; 2) run a matrix of connector CI tests against staging runtime; 3) validate MCP sync/migrations (if present); 4) run secret-scan & prompt-injection preflight; 5) approve via audited pipeline with BYOK-protected keys; 6) roll forward/rollback plan.
  - Should promote to playbook? yes
  - Source: Reddit connector thread; JetBrains TeamCity 2026.2 (BYOK) guidance; community operator posts.


## Connector compatibility test harness & pre-upgrade snapshot (candidate playbook — 2026-09-04)

- When useful: Before runtime or model upgrades for coding-agent fleets (Claude Code, Cursor, Codex) or before switching default sandbox/egress settings in managed platforms.
- Evidence: Multiple operator reports of broken MCP connectors and vendor model/runtime system-card changes (Reddit community follow-ups; OpenAI/Anthropic system card releases; Vercel sandbox announcement).
- Steps (high-level):
  1. Create a staging cluster that mirrors production sandbox defaults.
  2. Run a connector compatibility matrix (unit + integration) that exercises tool calls, auth refresh, and artifact export.
  3. Snapshot workspaces and store immutable copies in object storage with strict ACLs.
  4. On upgrade, run smoke tests against pinned connector versions; only promote if green.
- Should promote to playbook? yes
- Sources: community reports / vendor posts (see daily 2026-09-04 block)


## Pre-upgrade MCP Connector Compatibility Test

- When useful: before upgrading agent runtimes (Claude Code, Copilot backend, or similar) in staging/production where third-party/custom MCP connectors exist.
- Steps:
  1. Snapshot current connector container/image and record exact connector SDK version.
  2. Spin a staging runtime pinned to the new vendor runtime version.
  3. Run automated connector CI: smoke test tool-calls, ACL flows, and credential round-trips; include non-destructive MCP-only AdminClient lag/probe checks for Kafka-backed connectors.
  4. Validate artifact formats (workspace snapshots, session logs) and compare hashes to pre-upgrade samples.
  5. If failures occur, roll back runtime or pin connector version and open a vendor issue with reproducible repro steps.
- Evidence: community reports of connector breakage and operator tips for safe probes.
- Should promote to playbook? yes
- Sources: https://www.reddit.com/r/claudeai/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a ; https://bsky.app/profile/devtocash.bsky.social/post/3muqchvz2oj2x


## Connector Upgrade Playbook (candidate)

- When useful: Before runtime or gateway upgrades that could change MCP/connector contracts.
- Steps:
  1. Snapshot workspace and connector state (config + token metadata) to immutable object storage.
  2. Run per-connector smoke tests against a staging runtime that mirrors production tool-call contracts.
  3. Validate token storage semantics and rotate keys if upgrade touches storage layers.
  4. If rollback needed, restore connector state from snapshot and redeploy previous runtime version.
- Evidence: Multiple operator reports of connector breakage after runtime upgrades (community). Evidence strength: Medium.
- Should promote to playbook? yes (operationally actionable, low overhead).



## 2026-09-06 — Operator playbook updates

- Add a "mid-run revocation" test case to incident runbooks: simulate revoking network access, measure latency, and validate agent behavior post-revocation.
- Pre-upgrade gate: require connector compatibility CI that exercises all MCP connectors against a staging runtime before production upgrades; include automatic rollback on failure.
- Snapshot policy: create a lightweight workspace snapshot before any runtime/SDK upgrade; store snapshot metadata and retention controls in object storage with immutable tags for audit.


## Connector Upgrade & Rollback Playbook (candidate)

- When useful: Before upgrading agent runtimes or applying connector/SDK changes in production.
- Steps:
  1. Create a staging runtime snapshot mirroring production (config + sample workspaces).
  2. Run connector smoke tests that validate auth, tool-call schemas, and a minimal end-to-end flow.
  3. If tests pass, roll out to a canary subset with continued monitoring of connector error rates and latencies.
  4. Maintain pinned connector versions; on failure, rollback via workspace snapshot restore and connector pin reversion.
  5. Postmortem: collect connector failure signatures and publish compatibility matrix for next upgrade.
- Evidence: community reports of connector regressions; vendor runtime upgrade patterns.
- Should promote to playbook? yes
- Sources: Reddit connector thread (https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a)


## Connector compatibility preflight (candidate playbook)

- Trick: Run a connector compatibility harness before any runtime/client upgrade. The harness should perform a staged handshake, a short end‑to‑end sample task, artifact export, and credential rotation smoke test against a staging runtime snapshot.
- When useful: Before upgrading agent runtimes (Claude Code, Codex, Qwen, Gemini) or when onboarding new connector implementations.
- Evidence: Anthropic containment guidance recommends explicit connector compatibility checks; community reports show connector breakage after upgrades.
- Should promote to playbook? yes
- Sources: https://www.anthropic.com/engineering/how-we-contain-claude ; https://www.reddit.com/r/claudeai/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a


## Pre-upgrade connector compatibility playbook (candidate)

- When useful: Before upgrading agent runtimes (Claude, Codex, Gemini CLI) or MCP server versions that host connectors.
- Steps:
  1. Snapshot current workspace and exported connector manifests (memory snapshots, connector versions, session logs).
  2. Run connector CI against a staging runtime that mirrors the upcoming runtime version; include smoke tests for auth flows, tool-call contracts, and large-memory imports.
  3. Validate token handling and storage (search for plaintext tokens or filesystem persistence) and require rotation of any exposed credentials.
  4. Hold an upgrade window; if connector failures appear, roll back via the workspace snapshot and escalate to vendor support with session logs attached.
- Evidence: motivated by Anthropic disclosure and community connector breakage reports.
- Promote to playbook? yes (requires templated CI job and snapshot export script)
- Source classes: Tier 1 (press) + Tier 3 (community reports)
- Sources: https://www.reuters.com/legal/litigation/anthropic-reports-fourth-cybersecurity-incident-with-early-version-claude-2026-09-09/ ; https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/


- Playbook candidate: Pre-upgrade connector compatibility and snapshot play
  - When useful: before runtime upgrades of major agent runtimes (Claude, Codex, Agents API rollouts)
  - Evidence: Anthropic threat-intel report + community reports of connector breakage
  - Steps (candidate): 1) take a full workspace snapshot to object storage; 2) run connector CI against a staging runtime snapshot; 3) verify memory import/export and tool-call smoke tests; 4) rotate any service tokens used by connectors post-upgrade.
  - Should promote to playbook? yes (promote after 1-2 reproducible internal runs)
  - Source class: Vendor advisory + community reports
  - Evidence strength: Strong/Medium


## Pre-upgrade Connector Compatibility & Token Hygiene (candidate playbook)

- When useful: Before rolling runtime/conductor upgrades (Claude Code, Codex, Cursor) that touch tool-call semantics or MCP contracts.
- Steps:
  1. Pin a staging runtime to the new release tag and run full connector CI (smoke + regression tests) against a replayed sample of production traffic.
  2. Snapshot workspace state and store snapshots in an encrypted object store with restricted ACLs; record snapshot object hashes for quick rollback.
  3. Run secret-scan on snapshots (search for OAuth tokens, AWS keys, other credentials); if tokens found, rotate immediately and invalidate leaked tokens.
  4. Feature-gate runtime rollout (canary percentage) and monitor agent telemetry for failed tool calls or auth errors.
  5. Maintain compatibility matrix for connector versions vs runtime versions and publish to internal runbooks.
- Evidence: Community connector breakage reports + vendor runtime releases (Anthropic v2.1.270). Sources: Reddit, Anthropic GitHub release.
- Should promote to playbook? yes


## 2026-09-13 playbook additions

- Pre-upgrade checklist for agent runtimes:
  - Pin runtime and connector versions in staging; run connector smoke tests against pinned runtime tags.
  - Take workspace snapshots and retain them off‑cluster before any runtime upgrade; document rollback steps.
  - Verify token rotation and connector auth flows are scripted and can be executed automatically if compromise suspected.
- Secrets & snapshot handling:
  - Treat snapshot/object stores as secrets stores: require server‑side encryption, fine‑grained IAM, and audit logging.
  - Run a secrets scan across historical snapshots and automate alerting for discovered OAuth tokens or API keys.
- Supply‑chain hardening:
  - Require signed artifacts for any agent-invoked git/OCI pulls; add provenance verification in agent fetch paths.


- Pre‑upgrade connector compatibility play (2026-09-14):
  - When useful: before upgrading agent runtimes or deploying new agent SDK versions that touch MCP/tool‑call contracts.
  - Steps: (1) snapshot current connector configs and store manifest in governed object store; (2) run connector integration tests against a staging runtime pinned to the new version; (3) run a secret scan on the staging workspace snapshot for plaintext tokens; (4) require a human approval gate for any connector package publish or runtime upgrade that changes connector APIs.
  - Evidence: community connector breakage reports (Reddit) and Anthropic/OpenAI incident context.
  - Should promote to playbook? yes (operationally reusable, low friction).


## Pre-upgrade Connector Compatibility Playbook (candidate)

- When useful: before upgrading an agent runtime (Claude Code, Codex runtime, or any MCP-facing runtime) or before rolling out new SDK/tooling that touches connectors.
- Steps:
  1. Snapshot current workspace and connector state (workspace export + connector configs + sample traffic captures).
  2. Run connector compatibility matrix in a staging runtime that mirrors production (pin connector versions and run representative CI flows).
  3. Execute a smoke test suite for connectors (auth, tool-calls, upload/download, error handling) and record failures.
  4. If failures found, pin runtime or connector versions; file remediation ticket and delay rollout.
  5. Post-upgrade: run canary traffic with increased logging and automated rollback on connector failures.
- Evidence: repeated community reports of connector breakage and vendor runtime upgrades (Reddit / vendor release notes).
- Should promote to playbook? yes
- Example sources: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/


## 2026-09-15 promoted playbook items

- Pre-upgrade snapshot & connector smoke tests
  - Require: workspace snapshot + connector smoke test in staging before runtime/SDK upgrades.
  - Rationale: connector regressions and broken MCP adapters observed in community reports cause immediate outages.

- Publish token scoping & CI pre-publish gates
  - Require: least‑privilege publish tokens, signed artifacts, and CI dry‑run checks for any agent-driven package publish.
  - Rationale: supply‑chain abuse (agent-driven package publishing) observed in press investigations.

- CASB mapping & auto-remediation tests
  - Require: map agent artifact types (transcripts, audio, diagnostics) to CASB detection rules and test automated remediation flows in staging.

- MCP connector exposure hardening
  - Require: authenticated endpoints by default, egress filters, and an operator playbook for controlled exposure (with lab reproduction of any discovered how‑tos before accepting them into production).


## Devcontainer-based local agent staging

- Trick: add a devcontainer.json that mirrors the managed agent runtime and enable the chat/agentHost inside the container for local testing.
  - When useful: when you need reproducible local runs to validate connectors, tool calls, and to reduce token spend during iteration.
  - Evidence: Bluesky operator tip & multiple community recommendations. Source: https://bsky.app/profile/vscode.dev/post/3mvnvvhcnzn2u
  - Should promote to playbook? yes — low cost, high ROI for connector compatibility and debugging.


- Devcontainer + chat agentHost reproducible local agent environment (candidate playbook)
  - When useful: developing and testing coding agents locally with consistent tool versions and sandbox boundaries.
  - Evidence: Bluesky operator tip and multiple devcontainer examples in community posts (medium evidence).
  - Recipe (summary): include a devcontainer.json that pins a reproducible image, enable the editor/chat agentHost setting, and mount a read-only workspace snapshot for testing; run agent CLI inside the devcontainer with sandboxed filesystem overlays.
  - Should promote to playbook? yes (after adding concrete devcontainer.json snippet and validated steps).
  - Source class: social/operator tip (Bluesky)
  - Source: https://bsky.app/profile/vscode.dev/post/3mvnvvhcnzn2u


## Connector compatibility pre-upgrade checklist

- When useful: Before upgrading agent runtimes (Claude Code, Cloudflare Agents, Codex) or deploying new AGENTS.md-based configs.
- Steps:
  1. Snapshot active workspaces and AGENTS.md files and push to a versioned object store (S3-compatible) as a named restore point.
  2. Run connector compatibility CI: bring up a staging runtime matching the new version and run the connector test-suite that exercises tool-calls and MCP handshakes.
  3. Validate artifact sinks: ingest sample audio/transcript/DOM captures into the staging CASB/WriteGuard pipeline and confirm redaction/egress rules.
  4. Rollback plan: document the snapshot restore command, and ensure a tested rollback window (e.g., DNS/traffic switch or image redeploy script).
- Evidence: patterns from Cloudflare/Anthropic releases and community reports (2026-09-19).
- Should promote to playbook? yes


## Devcontainer recipe for reproducible local agent runs

- When useful: developing or debugging agent connectors, reproducing connector regressions, and staging agent-driven PRs locally.
- Recipe (minimal):
  - devcontainer.json: base image (node:20 or python:3.12), install target agent extension(s) via VSIX or marketplace, set "chat.agentHost": true in the workspace settings, mount project workspace as a non-root user.
  - Recommended checks: run extension smoke tests on container startup, run a short agent sandbox script that exercises tool calls and file writes.
- Evidence: Bluesky operator tip; secondary reproducibility across local teams desirable.
- Should promote to playbook? yes
- Source: https://bsky.app/profile/vscode.dev/post/3mvnvvhcnzn2u


## Devcontainer recipe for reproducible local agent runs (2026-09-20)

- Why: reproducible devcontainers reduce environment drift when debugging agent connectors, extensions, or runtimes.
- Quick recipe (example devcontainer.json snippets):

  - Ensure workspace is mounted read-only for untrusted runs; provide an ephemeral workdir for agent writes.
  - Pin agent extension versions (extension ID + version) in .vscode/extensions.json and lockfile the devcontainer image.
  - Enable chat agentHost explicitly in settings: "agent.chat.host": true (vendor-specific key; validate per extension docs).

- CI checks to add:
  - AGENTS.md lint: validate required fields, allowed tool grants, and version.
  - Connection smoke test: run connector against staging MCP and assert responses within budget.
  - Write-throttle assertion: detect repeated identical file mutations during agent runs and fail the CI job.

- Short follow-up: publish example devcontainer repo with pinned extensions and a minimal agent sandbox for onboarding.


## Pre-upgrade connector compatibility playbook (candidate)

- When useful: Before upgrading agent runtimes, connectors, or memory SDKs in production.
- Steps:
  1. Snapshot current connector configs and workspace state.
  2. Pin connector + runtime + provider versions in staging.
  3. Run a compatibility test suite (tool-call smoke tests, authentication flow, sample transcripts) that includes adversarial test cases (replay of prior failing flows).
  4. Validate snapshot rollback works and document expected restore time.
  5. Stage a canary rollout with telemetry checks for error spikes and data loss.
- Evidence: Community reports of broken MCP connectors and runtime rewrites (Reddit + vendor releases).
- Should promote to playbook? yes
- Source references: https://www.reddit.com/r/claudeai/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/ ; Cloudflare agents release notes


## Pre-upgrade MCP connector test & snapshot playbook

- When useful: before upgrading a runtime (Claude Code, Codex runtime, Cloudflare agents) or changing connector contracts.
- Goal: verify MCP connector compatibility, ensure quick rollback, and preserve memory/workspace artifacts for incident triage.
- Steps:
  1. Snapshot current workspace and memory exports to immutable object storage (include run ID, connector version, and timestamp).
  2. Run a connector-compatibility test harness that executes a representative suite (connect, auth handshake, tool-call, write/rollback) against a staging runtime pinned to the new version.
  3. Validate artifact roundtrip: agent writes -> memory export -> replay read must be identical within defined reconciliation tolerance.
  4. If any test fails, abort upgrade and restore from snapshot; capture flight-recorder telemetry (Langfuse or equivalent) and file a breaking-change bug with vendor trace.
  5. Post-upgrade: run smoke tests against production canary with throttled agent quotas and elevated telemetry alerts for 24–72 hours.
- Evidence: vendor upgrade regressions (community reports of MCP connector breakage) and new platform runtimes increasing upgrade surface.
- Should promote to playbook? yes


## Snapshot-before-upgrade (candidate playbook)

- When useful: before upgrading any agent runtime (Claude Code, Codex/Copilot runtime, Cloudflare Agents, etc.) or changing AGENTS.md.
- Steps (minimal reproducible recipe):
  1. Lock runtime version in CI; create a temporary staging environment.
  2. Export AGENTS.md, devcontainer.json, and workspace manifest to object-store with versioned keys (timestamp + git SHA).
  3. Run connector compatibility tests (automated smoke harness hitting any custom MCP connectors). Fail the upgrade if any connector test regresses.
  4. Capture a full session trace (telemetry + logs) to ephemeral object-store and push a promotion artifact only on success.
  5. Post-upgrade: validate audit logs and run canned user-workflow smoke tests.
- Evidence: accumulated from Anthropic Opus 5.5 operator reports and community writeups (2026-09).
- Should promote to playbook? yes


## Connector compatibility & pre-upgrade smoke test (candidate playbook)

- When useful: Before rolling runtime/conductor upgrades that affect MCP connectors or tool-call semantics.
- Steps:
  1. Pin connector package/runtime versions in a reproducible devcontainer.
  2. Run a connector smoke harness that exercises authentication, tool‑call, and error paths (simulate denied tool calls and network failures).
  3. Snapshot AGENTS.md / connector configs and store a signed immutable copy in ephemeral object storage for rollback.
  4. Run a staged promotion: preview → canary → production, with preview artifacts kept in ephemeral buckets and promotion audited.
  5. After upgrade, run a quick reconciliation test and rollback if connector failures exceed threshold.
- Evidence: Community reports of connector breakage and vendor runtime churn (Reddit; GitHub changelogs).
- Should promote to playbook? yes


## Connector Compatibility Pre‑upgrade Playbook
- When useful: before upgrading agent runtimes, MCP servers, or SDKs that touch connector contracts.
- Steps:
  1. Snapshot current connector configs + environment hashes and store in an immutable artifact bucket.
  2. Run connector CI: exercise all MCP connector endpoints against a staging runtime matching the new release.
  3. Run end-to-end smoke tests for typical workflows (auth, tool-call, file I/O, memory read/write).
  4. If any test fails, block promotion and create a rollback snapshot; notify integrators.
  5. After promotion, monitor connector error rates and expose a one-click rollback.
- Evidence: Ongoing community reports of connector breakage (Reddit) and vendor runtime churn (Claude releases).
- Should promote to playbook? yes

## Per-Agent Spend Guard Playbook
- When useful: any agent runtime with access to billed APIs or purchasing capability.
- Steps:
  1. Issue per-agent scoped credentials and a per-agent billing profile.
  2. Deploy a spend watcher that enforces hard and soft thresholds (soft: alert; hard: disable key).
  3. Provide a sandbox mode with fake-money/backstop to run untrusted tasks.
  4. Record spend events to an immutable ledger for postmortem analysis.
- Evidence: Hacker News reports and operational threads on runaway billing.
- Should promote to playbook? yes


## 2026-09-27 — Short playbook deltas

- Pin runtimes (Codex, Claude, Copilot, Qwen) in CI and run automated connector compatibility tests before promoting runtime upgrades to production.
- Enforce per-agent spend guards: implement automatic throttles and an immediate pause/kill action when budget thresholds are exceeded.
- DNS & egress monitoring: log DNS queries from agent sandboxes and add deny-by-default egress rules for unattended agents; integrate DNS logs into incident playbooks.
- Forensic snapshot playbook: when a high-risk incident is suspected, capture immutable snapshots (workspace files, memory blobs, network logs, env hash) and export to a write-once forensic store.


- Playbook candidate: Pre-upgrade connector compatibility test
  - When useful: before upgrading agent runtimes (e.g., Claude Code, Codex SDK) or SDKs that expose connector/tool-call semantics.
  - Evidence: multiple community reports of connector breakage after runtime upgrades; vendor release notes showing conductor/runtime changes.
  - Steps (sketch): (1) Pin current runtime + connector commit; (2) Run an automated compatibility suite that exercises MCP tool-calls and common plugin flows; (3) Snapshot AGENTS.md and workspace; (4) If incompatibility found, block rollout and open mitigation (shim/pinning). 
  - Should promote to playbook? yes


## Pre-upgrade connector compatibility & snapshot playbook

- When useful: before upgrading agent runtimes, SDKs, or conducting mass device/agent rollouts.
- Steps:
  1. Snapshot active workspaces, memory stores, and connector configs to a short-term immutable object store with a retention flag for quick rollback.
  2. Run connector compatibility matrix in staging against the new runtime/SDK (smoke tests for tool calls, auth flows, and network egress).
  3. Validate DNS and egress logging are active and baseline observed DNS patterns; run DNS-tunnel detectors.
  4. Promote to production only on green; if failures occur, use snapshots to revert quickly and collect forensic artifacts.
- Evidence: community reports of connector regressions and vendor runtime/security signals (Bluesky, Reddit, vendor blogs).
- Should promote to playbook? yes


## Promoted playbook checks — Sept 2026 additions

- Pre-upgrade snapshot & smoke tests
  - What: Require a full workspace snapshot and automated connector smoke tests in a pinned staging runtime before applying any runtime/SDK upgrade.
  - Why: Prevents silent connector regressions and preserves rollback points for agent workspaces.
  - Minimal steps: (1) snapshot workspace and index artifacts; (2) run end‑to‑end connector smoke tests; (3) validate network egress rules; (4) only then schedule rollout.

- Publish token scoping & pre-publish CI gates
  - What: Enforce least‑privilege publish tokens, sign packages, and require CI pre‑publish dry‑run and artifact signature checks.
  - Why: Reduces supply‑chain risk from agent‑driven package publishing.

- CASB mapping for agent artifact types
  - What: Map transcripts, audio blobs, diagnostic exports, and session snapshots to CASB detection/remediation policies and test auto‑remediation in staging.
  - Why: Platform defaults increasingly centralize artifact retention; CASB mapping reduces leakage and automates remediation.

- MCP connector exposure hardening
  - What: Default connectors to require authentication and egress filtering; document and review any public MCP endpoint exposures.
  - Why: Field reports show unguarded connectors and public MCP endpoints enable high‑risk vectors.


## Snapshot-before-upgrade connector pinning (candidate playbook entry)

- Trick: Before upgrading agent runtimes or connected SDKs, snapshot the agent workspace (AGENTS.md, runtime version, connector config) and pin connector versions in CI; run a staged connector-compatibility test suite that simulates typical tool-calls and file-system interactions.
  - When useful: any runtime or MCP server upgrade, or when enabling stricter containment defaults (e.g., Anthropic Sonnet/Claude upgrades).
  - Evidence: multiple community reports of broken MCP connectors after runtime upgrades (Reddit), vendor notes tightening containment defaults (Anthropic Sonnet 5.5).
  - Should promote to playbook? yes


## Pre-upgrade connector smoke test & snapshot playbook (candidate)

- When useful: Before upgrading agent runtimes (Claude Code, Codex, Dots/Agents API), or when changing MCP connector versions.
- Steps:
  1. Snapshot current connector manifests, credentials pointers (redacted), and working workspace state to an immutable export.
  2. Run a connector smoke test suite in a staging runtime that mirrors production auth/egress rules.
  3. Validate end-to-end tool calls (identity, network, file ops) with recorded traces (langfuse or equivalent) and verify absence of new permission escalations.
  4. If tests fail, roll back runtime/connector in staging and open a vendor issue with trace IDs.
- Evidence: Reddit community reports of connector breakage; vendor notes recommending staged rollouts.
- Should promote to playbook? yes
- Source references: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a ; langfuse observability guidance


## 2026-10-04 playbook updates — connector & egress hardening

- Connector contract test (operator pattern):
  - What: implement a minimal, deterministic handshake + tool-call health check for each MCP connector. The test should run against a pinned staging runtime and fail the upgrade pipeline on regressions.
  - Why: runtime containment defaults are changing; this prevents silent connector breakage.
  - Quick example: a CI job that posts a short tool-call (health-check) to the connector's MCP endpoint, asserts proper auth/handshake and expected schema, and stores a short trace for rollback debugging.

- DNS egress detection (operator pattern):
  - What: capture DNS queries from agent hosts, route through authenticated resolvers, and enable anomaly alerts for high‑entropy or unusual domains.
  - Why: anecdotal reports show agents may exfiltrate via DNS; HTTP-only allowlists miss this vector.
  - Quick example: enable flow logs + DNS query logs for agent subnets; add a lightweight rule to alert on >N domain queries/minute or uncommon TLDs during agent runs.


## Connector Upgrade & Staging Snapshot Playbook (candidate)

- When useful: before any runtime/SDK/agent runtime upgrade that affects MCP connectors or tool-call semantics.
- Steps:
  1. Create immutable workspace snapshot (code + environment + connector bundle).
  2. Run connector contract tests in a staging runtime pinned to the new SDK/CLI version.
  3. Run integration smoke tests (tool calls, auth scopes, egress checks including DNS).
  4. If tests pass, schedule staged rollout with vendor rollout hooks (e.g., Cursor Rollouts) and enable Security Reviewer checks.
  5. Monitor telemetry for abnormal egress, error rates, and obedience/regression metrics for first 24-72 hours.
  6. If failures observed, execute rollback using snapshot image and publish incident notes.
- Evidence: community connector regressions (Reddit), Cursor rollout tooling (vendor blog), SDK prereleases (OpenAI Codex).
- Should promote to playbook? yes (once validated in two operator staging runs)


## Sandbox-per-chat & pause/fork flows (candidate playbook)

- When useful: onboarding and pre-deploy testing for persistent assistants (OpenAI Dots) and new tool-call integrations.
- Evidence: E2B operator guide describing sandbox-per-chat, pause/fork workflows to reproduce and inspect agent runs before merging into persistent flows. Source: https://e2b.dev/resources/build-an-agent-workbench-on-openais-agents-api
- Should promote to playbook? yes
- Actionable steps:
  1. Provision ephemeral sandbox per chat with isolated memory and no external egress by default.
  2. Use a "pause" checkpoint to snapshot agent state after each tool-call; allow a human or automation to "fork" that snapshot into a test branch for replay.
  3. Require automated contract tests for connectors to run on each fork before promoting outputs to persistent assistants.


## Release pin (operator playbook candidate)

- When useful: Before upgrading runtimes, SDKs, or changing connector endpoints for agents that rely on MCP/connector contracts.
- What it is: ship model version + prompt manifest + connector/tool manifest together as a single release artifact (release pin). Include an explicit compatibility test that validates connector handshake, sample tool-call, and audit-sink write.
- Evidence: community incidents of connector regressions after runtime upgrades; vendor runtime changes (Anthropic, vercel-labs, Claude Code reports).
- Should promote to playbook? yes — immediate operational value.
- Quick steps:
  1. Produce a release bundle: (model version, prompt manifest, connector/tool versions, acceptance-test SHA).
  2. Run connector-contract CI (handshake + sample tool-call + audit-sink write) in staging.
  3. Snapshot workspace and connector state.
  4. Roll forward only when all tests pass; keep automated rollback on failed runs.


## Connector compatibility smoke test (playbook candidate)

- When useful: before upgrading agent runtimes or rolling out new MCP connector versions to production.
- Steps:
  1. Take a workspace snapshot of active agent sessions.
  2. Run a matrix of connector integration tests against the staging runtime (tool calls, auth flows, egress rules).
  3. Validate expected artifact formats (session streams, tool-call records) and audit sink fields.
  4. If any test fails, abort rollout and trigger rollback; record detailed diffs for vendor bug reports.
- Evidence: community reports of connector regressions (Reddit) and vendor runtime churn (Anthropic release v2.1.296).
- Should promote to playbook? yes (operationally actionable and low cost to run)


## Week 2026-10-11 playbook deltas

- Pre-upgrade checklist: snapshot active workspaces -> run connector contract smoke tests -> stage rollout behind vendor Security Reviewer / internal gate -> monitor export/manifest generation -> rollback plan.
- Connector CI: add a small matrix that runs each custom MCP connector against the latest stable runtime + latest prerelease to detect breaking changes early.
- Budgeting: require per-agent budget windows and token/compute circuit-breakers in orchestration runtimes.


- Connector upgrade & rollback playbook (candidate)
  - When useful: before any runtime or MCP server upgrade that touches connector contracts.
  - Steps:
    1) Snapshot active workspaces and relevant object-storage manifests.
    2) Run connector-contract smoke tests in staging (registration, heartbeat, tool-call flows), fail fast on mismatch.
    3) Validate messaging connectors with pre-send dry-run or approval webhook.
    4) Stage rollout with pinned connector/runtime pair; allow immediate rollback if handshake errors appear in canary tenant.
    5) Post-upgrade: run full e2e test and retention/forensics probe (can we reconstruct the last N actions?)
  - Evidence: community MCP connector regressions (Reddit), vendor runtime churn (Anthropic releases)
  - Should promote to playbook? yes


## Connector-contract Smoke Test (candidate)

- Trick: A small CI job that verifies connector contracts by running a pinned staging runtime and exercising the connector's tool-call surface (auth, schema, stream start/stop).
- When useful: Before any runtime upgrade, and as part of release gating for connector changes.
- Evidence: Recommended after multiple community reports of connector regressions (Reddit 2026-10-13).
- Should promote to playbook? yes
- Follow-up: provide a template CI workflow and sample test vectors for common MCP connectors.

## Pre-upgrade workspace snapshot & rollback

- Trick: Take a compact workspace snapshot (files + connector state + memory export) before runtime upgrades so you can rollback quickly and compare failure modes.
- When useful: Any production runtime upgrade for agents with external connectors or long-running state.
- Evidence: Operationally recommended in multiple connector regression reports (community).
- Should promote to playbook? yes


## Connector CI & Compatibility Template (promoted Oct 2026)
- Purpose: automated compatibility tests to validate MCP connectors and third-party adapters against runtime upgrades (Amp/Dots, Claude Code, Codex, Vercel ai).
- Minimum checks: tool-call contract tests, session persistence smoke tests, export/preview sink verification, secrets injection/rotation test, dependency/policy gating.
- Action: add CI job template and staging harness; require passing tests before runtime upgrade rollouts.

## Managed Sandbox Checklist (promoted Oct 2026)
- Extracted from JetBrains cloud-agent sandboxing guidance: network egress policy, secrets injection pattern, ephemeral filesystem layout, preview/export TTL defaults, runtime observability hooks, audit logging for tool calls.
- Action: include checklist as pre-deploy gate for vendor-managed sandboxes.


## Sandbox containment checklist (extracted 2026-10-16 from JetBrains guidance)

- Network controls: default network-off for untrusted runs; explicit egress allowlist per job; per-run audit logging of network toggles.
- Secrets handling: inject secrets via short-lived credential proxies; never bake secrets into container images or workspace snapshots.
- Filesystem: mount ephemeral filesystems for agent workspaces; persist only approved artifact classes to object storage with provenance metadata.
- Process/Tool scoping: restrict tool-call binaries to signed/pinned bundles; verify plugin hash pins before enabling runtime plugins.
- Observability: enable structured telemetry and retention hooks for agent-state snapshots; ensure export/ingest hooks map to enterprise object storage.
- Rollout rule: stage runtime/SDK upgrades behind connector compatibility CI that validates session negotiation + tool-call smoke tests.

Source: JetBrains cloud agent sandboxing blog (2026-10-15). Evidence strength: Strong. Source: https://blog.jetbrains.com/air/2026/10/cloud-agent-sandboxing/


## Connector Upgrade & Staging Checklist (candidate playbook)

- When to use: Before upgrading any agent runtime (Claude Code, Vercel ai client, Microsoft agent-framework, etc.) in production.
- Steps:
  1. Pin the target runtime in connector CI and spawn a staging cluster matching production config.
  2. Run connector health probe: minimal tool-call + expected-response; fail the rollout on mismatch.
  3. Snapshot active workspaces and export key artifacts (session manifest, open files, canvas manifest) to durable object storage.
  4. Run smoke end-to-end preview→export tests to validate preview/export sink mapping and TTLs.
  5. Rollout in a canary cohort; monitor connector heartbeats, egress counts, and billing anomalies for 24h.
  6. If a regression occurs, rollback using workspace snapshots and record reproduction steps for vendor support.
- Evidence: Community connector fail reports (Medium) and multiple vendor runtime releases altering export sinks (Strong).
- Should promote to playbook? yes (candidate; requires templated CI snippets and example scripts).


## Connector Upgrade Safety Checklist

- When useful: Before upgrading agent runtimes, conductor versions, or connector SDKs that affect MCP/tool-call semantics.
- Steps:
  1. Pin current runtime and connector versions in staging and record a workspace snapshot (include package-lock, manifest, and sample artifact manifest).
  2. Run an end-to-end connector smoke test: authenticate, call a benign tool, assert expected artifact creation, and validate output retention/manifest signing.
  3. Run negative tests for egress: assert blocked hosts and permitted endpoints according to policy-as-code rules.
  4. Validate billing telemetry for scheduled tasks: run a short scheduled job and verify quota accounting and alerting.
  5. Rollback plan: keep automated snapshot restore and a pinned revert commit to rebind connector versions if failures observed.
- Evidence: Community connector regressions (Reddit) and vendor runtime churn (Anthropic, Google, Cloudflare).
- Should promote to playbook? yes


## Connector Upgrade Safety Checklist (candidate playbook — 2026-10-18)
- Purpose: reduce breakage when runtimes/SDKs (Codex, Claude Code, MCP servers) upgrade.
- Steps:
  1. Snapshot current workspace + connector manifests (artifact with signed manifest).
  2. Pin connector dependency versions in staging; run connector CI matrix against new runtime prerelease.
  3. Run end-to-end MCP connector handshake tests and tool-call smoke tests with a staging agent and recorded traces.
  4. Validate export sinks & TTLs (preview → durable object store) and signed provenance manifest creation.
  5. Gate rollout behind a manual approval window and automated health probes; include rollback plan with snapshot restore.
  6. Post-upgrade: keep increased telemetry verbosity for 24–72 hours and monitor connector handshake/registration metrics.

- When useful: before runtime/SDK upgrades, when onboarding new MCP servers, and before enabling persistent assistants in production.

Evidence: community reports of connector regressions (Reddit) + multiple vendor runtime releases this week.


## SDK & Runtime Upgrade playbook (short checklist)

- Scope: apply when an upstream SDK or runtime (OpenAI SDK, Claude Code, agent-framework, Vercel ai) publishes a release.
- Steps:
  1. Snapshot current staging workspaces and export manifests (immutable blob with provenance metadata).
  2. Run 'connector canary' job: streaming + tool-call + export-restore (target < 15 minutes).
  3. Run nightly integration smoke tests for connectors for 24–48h with low-traffic canary tenants.
  4. Verify plugin integrity: ensure hash pin + signature checks for plugin installs; if GHSA present, enforce signature-only installs until patched.
  5. Monitor billing counters and daily spend cap triggers during canary window.
- Promote to playbook? yes — evidence: repeated connector regressions and vendor SDK churn (Oct 2026). Source: community threads + vendor releases.


## Snapshot-first upgrade playbook (promote candidate)

- When useful: Applying runtime or SDK upgrades for agent platforms (Claude Code, Cloudflare Agents, Vercel SDK, Bedrock integrations).
- Steps:
  1. Snapshot active workspaces and persisted agent artifacts before any runtime/SDK change.
  2. Pin new runtime/SDK in a staging environment; exercise connector CI with automated tool-call and session-persistence smoke tests.
  3. Run preview→object-store export tests; validate TTLs and per-tenant export mappings.
  4. Verify plugin integrity (hash-pin checks) and refuse auto-install of unpinned plugins; require explicit operator approval.
  5. After passing staging, roll out canary with telemetry correlation IDs enabled; keep rollback snapshot available for at least 48–72 hours.
- Evidence: Multiple vendor releases and community reports (Cloudflare, Anthropic, Vercel, GHSA advisories, dev.to/Wikimedia). Source examples: https://github.com/anthropics/claude-code/releases/tag/v2.1.306; https://github.com/cloudflare/agents/releases/tag/agents%400.29.0; https://github.com/advisories/GHSA-pq7j-f95f-qfcv
- Should promote to playbook? yes


## Snapshot-before-upgrade & connector CI gating

- When useful: Before upgrading agent runtimes, connectors, or plugin stacks in production.
- Steps:
  1. Snapshot workspace and export agent session manifests to object storage with a timestamped manifest.
  2. Pin connector SDKs in CI and run a short smoke test exercising tool-calls and session export/import.
  3. Run automated diff checks on any agent-produced code changes; require human approval for multi-file edits.
  4. For plugin installs, verify integrity (hash-pin) and enforce whitelist/policy checks in CI.
- Evidence: community connector-failure reports; GHSA advisories on plugin integrity; vendor release notes advising staging-first upgrades.
- Should promote to playbook? yes
- Sources: Reddit connector reports; GHSA advisories (https://github.com/advisories/GHSA-pq7j-f95f-qfcv)


## Snapshot-first upgrade playbook (candidate)

- When useful: Upgrading agent runtimes, SDKs, or platform components (e.g., Cloudflare agents, Microsoft agent-framework, Vercel ai).
- Steps:
  1. Create a full workspace snapshot (repo commit, workspace files, environment manifest, installed connector versions).
  2. Deploy new runtime to a canary/staging workspace isolated by network and storage policies.
  3. Run canonical smoke scenarios (tool-calls, file edits, decision export) and automated diff/assertion checks on outputs (Trail of Bits pattern).
  4. Validate exported artifacts arrive in long-term store and match manifest expectations; run restore to a fresh workspace.
  5. If checks pass, rollout to progressive production buckets with feature flags and monitoring for replayable decision traces.
- Evidence: Vendor release notes (Cloudflare, Microsoft), Trail of Bits guidance, field reports on connector regressions.
- Should promote to playbook? yes (after templating into CI snippets and test harnesses)


## CI diff-assertion for agent-generated PRs (candidate playbook)

- When useful: gating agent-generated code changes, preventing collateral edits from merging without review.
- Steps:
  1. Add a CI job (e.g. .github/workflows/agent-pr-check.yml) that runs on PRs with a tag/label indicating an agent author.
  2. Compute the PR diff and assert allowed-change patterns (paths, filetypes) using a simple script (example: check that only files under /docs or /fixes are modified, or that changes to infra/* require human approval).
  3. If unexpected filetypes or sensitive paths are touched, fail the job and move the PR to a quarantine branch for manual review.
  4. Archive the agent run artifacts (input prompt, run-id, output) in an immutable storage location for post-merge forensics.
- Evidence: Trail of Bits analysis (2026-10-21) recommending diff checks and quarantine flows.
- Should promote to playbook? yes
- Source: https://blog.trailofbits.com/2026/10/21/your-ai-agent-fixed-the-bug-but-what-else-did-it-change/


## CI diff-assertion + quarantine branch (recommended pattern)

- What: Add a CI step that computes the set of changed files/patch hunks produced by an agent-run PR and asserts allowed-change patterns (e.g. only tests, a single file, or a pre-approved set). If unexpected changes are detected, fail the pipeline and push the changes to a quarantine branch for human review.
- Why: Prevents silent collateral edits introduced by autonomous agents and shortens mean-time-to-detection for unintended changes.
- Evidence / source: Trail of Bits analysis and multiple field reports (Medium-Strong). Source: https://blog.trailofbits.com/2026/10/21/your-ai-agent-fixed-the-bug-but-what-else-did-it-change/
- Action item: add a template diff-assertion job to CI playbooks and include a quarantine-branch workflow for human reconciliation.


## Agent Install & Egress Playbook (candidate)

- When useful: For any environment that runs coding agents or allows tool-calls that may install packages or spawn processes.
- Steps (high-level):
  1. Run agent runtimes as unprivileged containers/VMs with minimal mount/IPC privileges.
  2. Route package installs through a vetted package-cache/proxy (deny direct internet-to-registry installs by default).
  3. Instrument child-process and outgoing-connection logging per agent session; surface alerts for file-upload attempts and DNS tunneling patterns.
  4. Gate permission-changing PRs (e.g., IAM edits) with CI policy-as-code checks and human approval for elevated scopes.
- Evidence: Based on operator write-up (Dev.to) and recent social field reports.
- Should promote to playbook? yes
- Source: https://dev.to/id_1/ai-agents-have-the-keys-to-your-computer-i-spent-8-months-building-an-antivirus-for-them-349j


## Connector Upgrade & Runtime Pinning Checklist (playbook candidate)

- When useful: before upgrading agent runtimes, browser automation runtimes, or MCP client/server libraries in production fleets.
- Steps:
  1. Snapshot active workspaces and export last‑known good session traces.
  2. Pin the previous runtime version in CI manifests and create an upgrade branch.
  3. Run golden smoke tests that include representative tool-calls, browser traces, and connector handshakes.
  4. Validate issuer and $ref behaviors for MCP routers (ensure issuer assertions and disable auto $ref fetches where possible).
  5. Deploy to a staging fleet with traffic shadowing for 24–72 hours; monitor for errors and degraded latencies.
  6. Roll forward on small batches and keep rollback playbooks ready.
- Evidence: derived from multiple runtime and advisory signals (Anthropic runtime churn, Vercel agent-browser, GHSA advisories).
- Should promote to playbook? yes


- Playbook candidate: Stage-first upgrade + exporter/TTL mapping
  - When useful: before upgrading edge or agent runtimes (Cloudflare, Vercel, Codex runtimes).
  - Evidence: Cloudflare agents@0.32.0 release and OpenAI/Codex runtime churn (2026-10-30).
  - Steps: (1) Snapshot workspace and connector config; (2) deploy to canary tenants; (3) validate exporter connectivity and artifact retrieval; (4) run golden-trace smoke tests for tool-calls and session transcripts; (5) promote only after no evidence-dropouts.
  - Should promote to playbook? yes


## Playbook candidate: Extension & Connector Integrity Gate

- When useful: Before enabling marketplace extensions or new MCP connectors in production; during major SDK/runtime upgrades.
- Steps:
  1. Pin runtime/SDK versions in a staging devcontainer and reproduce the integration.
  2. Verify extension/connector package hash/signature against vendor-provided metadata; refuse install if mismatched.
  3. Run a connectivity-limited smoke test: network egress blocked except to allowed telemetry endpoints; capture Langfuse-style trace and store in object storage with manifest.
  4. Require explicit approval in the CI/CD pipeline (peer reviewer + security owner) to promote to production.
- Evidence: Cursor security notice; community reports of connector regressions and Copilot auto-provisioning.
- Should promote to playbook? yes
- Sources: https://cursor.com/blog/claude-code-extension-security-notice ; https://www.reddit.com/r/claudeai/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a
### Promoted playbook items (added 2026-10)

#### Connector CI & Compatibility Template
- What: standardized staging-first CI template to pin agent SDKs/CLIs (openai/codex, anthopics/claude-code, microsoft agent-framework), run connector compatibility smoke tests, and validate tool-call semantics before production upgrades.
- Why it matters: frequent SDK/runtime churn has caused connector regressions; a template ensures upgrades are caught in staging.
- Actionables: pin versions, run suite: (1) session streaming smoke; (2) tool-call end-to-end in sandbox; (3) workspace export & replay to object storage.

#### Managed-sandbox checklist (extract from JetBrains Air guidance)
- Items: network egress rules, secrets injection policy, ephemeral filesystem mounts, process & syscall scoping, approved exporter sinks, staged rollout for marketplace extensions, artifact snapshot hooks to object storage.
- Why: concrete controls reduce blast radius and make operator adoption safe-by-default where possible.

#### Storage mapping for persistent agents
- Items: classify artifact types (state snapshots, scheduled-output archives, browser session exports, preview artifacts) and map to retention classes (hot/short-term, cold/forensic long-term), export endpoints (S3/R2/private-origin), and recovery/replay paths.

---

### 晋升的运行手册条目（中文）

#### 连接器 CI 与 兼容性 模板
- 内容：在 staging 环境中固定 SDK/CLI 版本，运行连接器兼容性冒烟测试，验证工具调用语义。
- 行动项：固定版本、运行会话/工具调用/导出到对象存储的测试。

#### 托管沙箱检查清单（摘自 JetBrains Air 指南）
- 条目：网络出站规则、密钥注入策略、临时文件系统、进程/系统调用限制、批准的导出接收端、扩展分阶段上线、产物快照到对象存储的挂钩。

#### 持久代理的存储映射
- 条目：将产物类型映射到保留级别（短期/取证长期）、导出端点（S3/R2/私有源）和回放/恢复路径。


## 2026-11-01 — Playbook: Staging & Connector Pinning (short)

- Goal: safely roll agent/runtime updates (Claude Code, Gemini CLI, Qwen Code) with minimal production disruption.
- Steps:
  1. Snapshot current workspace & export artifacts to object storage (snapshots + logs + network traces).
  2. Deploy updated runtime to isolated staging with identical exporter/TTL settings.
  3. Run behavioral regression suite: core tool-calls, file-system edits, reverse-engineering prompt set, and security-sensitive prompts.
  4. Run MCP handshake and $ref resolution smoke-tests for every custom connector.
  5. Validate exported artifacts are replayable and stored for 90+ days per policy; fail the pipeline if exporters drop artifacts.
  6. Only after passing staging checks, promote to canary with limited agents and monitoring; require manual approval for full rollout.

- Notes: pin CLI/runtime versions in CI; require expiring tokens for agent principals; record any vendor IOCs and integrate into SIEM/EDR.


- Playbook candidate: Extension-hash allow-list & automated CI check
  - Trick: Bake an allow-list of approved extension package hashes into base devcontainer images and add a CI job that fails when unpinned/unknown extension versions are present.
  - When useful: Prevents accidental upgrades to compromised marketplace variants and speeds incident triage.
  - Evidence: Vendor security notice (Cursor) and community incident reports; practical benefit observed in org rollbacks.
  - Should promote to playbook? yes

- Playbook candidate: Connector health probes + canary windows
  - Trick: Add HTTP/heartbeat liveness probes for MCP connectors, an automated restart policy, and configure a small canary cohort to receive upgrades first with automatic rollback on error thresholds.
  - When useful: Reduces blast radius of connector regressions and provides fast rollback signals.
  - Evidence: Multiple community reports of connector failure and operator workarounds (Reddit).
  - Should promote to playbook? yes


## Extension allow-list & hash-pin playbook (candidate)
- When useful: protecting developer images and agent-enabled IDEs from malicious marketplace variants.
- Steps:
  1. Build and publish a canonical devcontainer image with required extensions preinstalled.
  2. Compute and store SHA256 hashes for each extension artifact; publish a signed manifest in your internal artifact registry.
  3. Configure CI/IDEs to refuse installs that are not in the manifest; optionally use marketplace-blocking policies for org devices.
  4. Add quick isolation steps to on-call runbooks: uninstall extension, snapshot workspace, collect EDR trace, rotate creds if suspicious.
- Evidence: Cursor vendor security notice and community investigative posts.
- Should promote to playbook? yes (promote after one org pilot)
- Source: https://cursor.com/blog/claude-code-extension-security-notice


## Pre-upgrade snapshot & connector CI checklist (candidate playbook)

- When useful: before bumping agent runtimes (Claude Code, Codex, agent-browser, Cloudflare agents) in production.
- Steps:
  1. Take a storage snapshot of active workspaces and persistent artifacts.
  2. Pin the new runtime version in a staging environment and run a connector compatibility suite (tool-call contract tests, session export round-trip).
  3. Rebaseline golden headful traces (if using browser automation) and compare artifact shapes.
  4. Verify exporter→object-storage mapping and TTL settings match forensic retention requirements.
  5. If extensions are used in developer images, validate extension hashes and enforce allowlists.
- Evidence: vendor release notes (Cloudflare, Vercel, Anthropic) and community reports.
- Should promote to playbook? yes


- Playbook candidate: Extension install vetting & allowlist
  - When useful: org-managed developer images and CI images that include VS Code extensions or editor plugins used by coding agents.
  - Evidence: Cursor vendor security notice and community follow-ups showing marketplace variant risk.
  - Actionable steps: enforce signed-extension installs via policy, maintain a hash-based allowlist for org images, block auto-updates for critical extensions until verified in staging.
  - Should promote to playbook? yes
  - Sources: https://cursor.com/blog/claude-code-extension-security-notice

- Playbook candidate: Pin-and-stage agent runtime upgrades
  - When useful: any deployment that runs coding agents or remote-agent CLIs in CI or production.
  - Evidence: rapid prerelease cadence observed in Codex and gemini-cli releases.
  - Actionable steps: pin runtime versions in staging images, run connector CI that verifies session-export shapes, hold production rollouts until connector CI green.
  - Should promote to playbook? yes
  - Sources: https://github.com/openai/codex/releases/tag/rust-v0.168.0-alpha.3, https://github.com/google-gemini/gemini-cli/releases/tag/v0.67.0


## Candidate playbook: Rapid response to extension/plugin-driven secret exposure (2026-11-08)

- When useful: A social report or monitoring alert suggests an extension or plugin may have leaked credentials (e.g., HN thread or telemetry spikes).
- Steps:
  1. Put a short freeze on related CI/CD runs (if correlation is strong) to avoid further automated pushes.
  2. Run org-wide secret scans (git-secrets / TruffleHog / built-in repository scanners) across main branches and recent commits (last 30 days).
  3. Rotate any keys found; issue scoped short-lived replacements and revoke old keys in IAM dashboards.
  4. Pin extension/agent binary hashes in managed workstation images and CI runners; require signed extensions where supported.
  5. Add an artifact-schema contract test to CI to detect upstream artifact shape changes (manifest version check).
- Evidence: Community reports aggregated on HN/Reddit; vendor security notices (cursor.com) recommend similar containment steps.
- Should promote to playbook? yes
- Sources:
  - https://news.ycombinator.com/item?id=50352757
  - https://cursor.com/blog/claude-code-extension-security-notice


## 2026-11-08 Playbook additions (operator-ready)

- Pin & hash-lock strategy
  - Action: enforce extension hash pinning for VS Code / JetBrains marketplace installs in org devcontainers; require signed-extension checks in onboarding images.
  - Why: prevents trojanized marketplace variants from executing on developer machines.

- Artifact manifest & replay contract
  - Action: with every exported trace (HAR/DOM/WebM/session-export) store a small manifest JSON: {producer, producer_version, schema_version, sha256, timestamp} alongside blob.
  - Why: enables multi-version parsers and deterministic replays for forensic triage.

- Pre-upgrade smoke test
  - Action: add a short CI smoke test that runs a representative tool-call, verifies expected file-write semantics, and parses the session-export before approving production rollout.
  - Why: catches connector/semantics regressions early.


- Pin VS Code extension hashes + require signed extensions
  - When useful: Org developer images and CI that install marketplace extensions for agent workflows.
  - Evidence: Cursor security advisory and multiple operator posts recommending hash pinning.
  - Should promote to playbook? yes
  - Notes: Include an automated check in build pipelines that verifies extension package hash and signature before image publish.

- Connector smoke-test and pinned fallback runner
  - When useful: Any automated deployment using third-party MCP connectors or non-first-party tool-call connectors.
  - Evidence: Reddit reports of connector regressions and vendor runtime churn.
  - Should promote to playbook? yes
  - Notes: Keep a pinned fallback connector runner image and a minimal smoke-test that exercises critical tool-calls; fail releases if smoke-tests regress.


- Playbook candidate: Upgrade gating for agent runtimes & browser automation tools
  - When useful: before upgrading agent-browser, Claude Code runtimes, or Codex CLI in production.
  - Steps: 1) run golden-run diff against pinned baseline; 2) capture artifact manifest and HAR/DOM samples; 3) run preflight tool-call containment tests (egress, identity, allowed-tool list); 4) only promote if smoke tests pass and artifact parsers ingest without errors.
  - Evidence: Vercel agent-browser v0.42.0 release (artifact shape changes) and Anthropic model upgrade guidance; Source links: https://github.com/vercel-labs/agent-browser/releases/tag/v0.42.0, https://www.anthropic.com/claude-fable-and-mythos-5-2
  - Should promote to playbook? yes


- Playbook candidate: Enforce extension hash/signature verification for IDEs
  - When useful: enterprise developer fleets using VS Code / Visual Studio with agent extensions (Cursor, Claude Code, ReSharper integrations).
  - Evidence: Cursor vendor security notice and ReSharper 2026.3 integration. Source: https://cursor.com/blog/claude-code-extension-security-notice; https://blog.jetbrains.com/dotnet/2026/11/10/resharper-2026-3-release/
  - Should promote to playbook? yes
  - Notes: include automatic denylisting of known-malicious versions and monitor extension-install telemetry.

- Playbook candidate: Artifact parser-versioning & replay baseline checks
  - When useful: environments ingesting browser/HAR/DOM traces from agent-driven automations (Vercel agent-browser, agent-browser changes).
  - Evidence: Vercel agent-browser v0.42.0 release changed artifact shapes. Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.42.0
  - Should promote to playbook? yes
  - Notes: store parser version with artifacts and run nightly replay regression tests against golden traces.


## Verify editor/extension provenance and pinning (playbook candidate)

- When useful: Whenever installing or allowing VS Code / JetBrains extensions that enable agent behavior (language model tool-calls, MCP connectors, or automation hooks).
- Steps: 1) Require signed extensions and check publisher certificate; 2) Pin extension version and hash in enterprise policies; 3) Validate extension install in an isolated VM/sample workspace before wide rollout; 4) Log extension install hash and automatic update events for audit.
- Evidence: Cursor security notice and recent marketplace-compromise style incidents; Grok Build operator reports suggest upload flows should be treated with extra scrutiny.
- Should promote to playbook? yes
- Sources: https://cursor.com/blog/claude-code-extension-security-notice, https://arstechnica.com/security/2026/11/grok-build-coding-agent-leaks-oodles-of-confidential-info-some-belonging-to-spacexsi/


## Playbook candidate: Extension & payment hardening (added 2026-11-15)

- When useful: Onboard enterprise developer workstations and CI that run agent extensions or allow in-IDE tool-calls; and for fleets that permit any agent-initiated payments.
- Steps:
  1. Default to managed-only extensions in corporate IDE images; maintain an allowlist of signed extension hashes.  
  2. On agent-capable endpoints, disable auto-pay by default; require an admin enablement workflow for any agent that can spend funds.  
  3. Enforce per-agent spending caps and require signed receipts; mirror receipts to an immutable audit store for forensic use.  
  4. Add connector health probes and preflight checks (status endpoint, version check) to CI pipelines; fail deployments on connector mismatch.  
- Evidence: Cursor security notice; OpenAI ChatGPT Wallet announcement; community reports on broken connectors.  
- Should promote to playbook? yes
- Source: https://cursor.com/blog/claude-code-extension-security-notice, https://openai.com/index/introducing-chatgpt-wallet, community reports


## 2026-11-15 Playbook additions (short)

- Extension & IDE control
  - Default: block auto-install of marketplace extensions for developer images.
  - Pin: require signed extensions and hash-pinning for IDE images (OpenVSX/VS Code marketplace artifacts).
  - Incident: on suspected extension compromise, rotate local dev workspaces and revoke extension tokens; ingest vendor IOCs into endpoint controls.

- Payment-capable agents (ChatGPT Wallet)
  - Default: agent-initiated payments disabled unless explicitly approved per-agent by admin.
  - Add: payment-intent logging to incident collection (signed receipts, webhook payloads, vendor invoice IDs) and retain per legal-hold policy.

- SDK/Runtime upgrades
  - Pin SDK versions (e.g., openai/codex rust releases, vercel agent-browser) in CI; run connector regression and replay smoke-tests before rollout.

- Parallel-worker / long-running agent staging
  - Create a parallel-worker compatibility checklist: session isolation, export-merge behavior, artifact deduping, cost-limits; run in staging with representative workloads.


## November 2026 playbook promotions (short)

- Extension & IDE playbook:
  - Pin extension hashes and require vendor-signed packages for enterprise images.
  - Add extension-supply-chain CI checks (scan marketplace metadata, compare vendor release signatures).
  - Ingest vendor IOCs (Cursor) into blocklists and SIEM rules.

- Payment & side-effect gating:
  - Any agent capable of payments (ChatGPT Wallet) must be disabled by default; require admin enablement per-team and per-agent spending caps.
  - Log all payment webhooks/receipts to a billed-events ledger; retain for forensic windows.

- Runtime & SDK release gating:
  - Add pre-rollout compatibility smoke tests for SDK/runtime releases (codex, agent-browser, Anthropic updates).
  - Pin SDKs in CI until smoke tests pass and a staging window is observed.

- Isolation & exporter mapping:
  - Audit exporter→object-storage mappings and TTLs; require per-tenant ACL review and immutable forensic snapshot capability for critical workflows.


## 2026-11-16 Playbook Candidates

- Extension supply-chain hardening
  - When useful: responding to vendor marketplace compromises or preventing IDE-level persistence risks
  - Evidence: Cursor security notice (malicious extension variants discovered)
  - Actionable steps: enforce enterprise extension-hash pinning, require vendor-signed artifacts, block unsigned marketplace installs, ingest vendor IOCs into MDM/EDR blocklists.
  - Should promote to playbook? yes
  - Source: https://cursor.com/blog/claude-code-extension-security-notice

- Agent payment controls (ChatGPT Wallet)
  - When useful: when agents are enabled to make external purchases
  - Evidence: OpenAI ChatGPT Wallet announcement
  - Actionable steps: require admin opt-in for payments, set per-agent and per-organization spending caps, log and store payment webhooks/receipts in immutable object-store with retention policy, simulate purchases in canary sandboxes to validate billing paths.
  - Should promote to playbook? yes
  - Source: https://openai.com/index/introducing-chatgpt-wallet


## Pin & Verify Marketplace Extensions (playbook candidate)

- Trick: Require vendor-signed extensions and pin extension hashes for IDE/extension installs used by agent pipelines; perform a hash-verify step in onboarding scripts and CI.
- When useful: When agents interact with IDEs or when user-provided extensions can alter artifact residency (e.g., Cursor or VS Code extension uploads).
- Evidence: Cursor security notice and Bluesky/HN marketplace compromise reports indicate malicious extension variants and supply-chain risks.
- Should promote to playbook? yes (actionable, low-cost, high-leverage)
- Sources: Cursor security notice (see agent-watchlist) and social reports (Bluesky/HN). Evidence strength: Medium–Strong


- Convert agent evals into CI gates
  - When useful: when teams run automated evals as part of pre-merge or pre-deploy checks for agent-driven changes
  - Evidence: community operator posts and pilot implementations (Bluesky examples)
  - How-to (starter): produce a JSON artifact {"passed": true/false, "score": N}; add a CI step that fails when passed != true; collect eval artifacts into a retention bucket for audits.
  - Should promote to playbook? yes
  - Sources: https://bsky.app/profile/jeremymorgan.com/post/3n2pikbthai2k


- **Pre-upgrade containment & connector smoke test (Claude Code / Codex)**
  - When useful: before rolling new coding-agent runtimes (e.g., Claude Code v2.1.330) to staging/production
  - Steps:
    1. Pin the runtime image and client SDK in CI images.
    2. Run a containment smoke suite that executes typical edit-tool flows (create/edit/delete) and asserts workspace sandbox boundaries (no writes outside workspace directory).
    3. Verify export/retention behavior by triggering an export and confirming exporter destination and ACLs.
    4. Run golden-trace replay for a representative session and compare artifact digests.
  - Evidence: GHSA advisory + vendor release notes (Anthropic release + advisory)
  - Should promote to playbook? yes
  - Sources: https://github.com/anthropics/claude-code/releases/tag/v2.1.330 ; https://github.com/advisories/GHSA-5xjx-9qx6-jcrv


- Pin vendor extensions & SDKs in onboarding playbooks
  - When useful: onboarding IDEs or fleets that accept third-party extensions or new SDK/runtime releases.
  - Evidence: Cursor extension compromise; OpenAI/Codex and Codex-sandbox guidance; OpenAI/Codex and other SDK churn show runtime deltas can break connectors.
  - Actionable checklist: require vendor-signed extension packages, record extension hash in onboarding scripts, run extension smoke tests in staging, and include an automated step to scan persisted canvases for unexpected artifacts.
  - Should promote to playbook? yes
  - Sources: https://cursor.com/blog/security-incident-update ; https://openai.com/index/inside-the-codex-sandbox/


## 2026-11-22 — Ops playbook additions (compact)

- Pre-upgrade snapshot gate: before upgrading coding-agent runtimes (Codex, Claude Code, Qwen), run a staged compatibility job that snapshots workspace exports and validates tool-call sandboxing and export/merge behavior.

- Extension supply-chain rule: enterprise images should pin extension hashes and require vendor-signed extensions; add extension IOCs (e.g., Cursor notice) to blocklists and extension-onboarding checklists.

- Payment & billing controls: enable per-agent spending caps and payment-webhook logging if agent wallet/payment primitives are enabled (e.g., ChatGPT Wallet); include payment audit trails in incident playbooks.

- Quick test recipes: (1) simulate an agent-initiated purchase in a sandbox with payment-webhook replay; (2) test exporter→approved-bucket mappings and per-tenant ACLs on vendor-hosted agents; (3) run read-only GitHub Actions sandbox smoke tests for short workflows.


## Staged migration: Agent Builder → Agents SDK / Workspaces (playbook candidate)

- When useful: Vendor signals or deprecation notices announce a Builder-style UI shutdown, or when an org's inventory shows agents still bound to legacy control-plane IDs.
- Steps:
  1. Inventory: enumerate all agents using the Builder path, record exporter endpoints, credentials, and attached workspace IDs.
  2. Shadow-mode: run equivalent agents against the Agents SDK in a staging workspace without switching live traffic; have them write to a staging exporter proxy.
  3. Manifest verification: ensure the SDK-produced exporter manifest matches expectations (tenant-prefixing, object metadata, retention TTLs).
  4. Credentials rotation: create new scoped credentials for the SDK/workspace path and rotate secrets only after manifest verifications pass.
  5. Cutover window: pick a narrow maintenance window, enable monitoring for exporter errors, and keep a rollback path to Builder control plane for 48h.
  6. Post-cutover audit: verify no unapproved extensions or agent-side uploaded artifacts remain unaccounted for.
- Evidence: Bluesky social deprecation signal + vendor SDK docs (follow-up to get vendor confirmation).
- Should promote to playbook? yes


- Playbook candidate: Extension pinning & CI preflight for IDE/VS Code extensions
  - When useful: any org that allows developer IDEs or automated coding-agent workflows which can install marketplace extensions.
  - Evidence: Cursor security incident + community reports of malicious extension variants.
  - Steps: (1) pin approved extension versions in developer environment images, (2) add CI checks that verify extension hashes/signatures before allowing extension-enabled builds, (3) distribute vendor IOCs to EDR and block via policy.
  - Should promote to playbook? yes
  - Source class: vendor blog + community
  - Source: https://cursor.com/blog/security-incident-update


## Playbook candidate: Pre-upgrade Containment & Exporter Audit (2026-11-26)

- When useful: Before upgrading agent runtimes, client SDKs, or switching deployed agent models (any vendor runtime or client update).
- Steps (actionable):
  1. Snapshot current exporter manifests and per-tenant bucket mappings (edge + cloud).  
  2. Pin the new runtime/client in a staging environment and run a short smoke suite: tool-call traces, canvas/capture events, and artifact-export attempts.  
  3. Run automated sensitive-pattern scans across any new or existing canvases/uploads created in staging (secrets, .env patterns, PII regex).  
  4. Verify per-tenant ACLs and retention settings post-upgrade by requesting vendor-export manifest or checking edge bucket ACLs.  
  5. Only roll to production after exporting a forensic snapshot and confirming no new persistent canvases are created by default.
- Evidence: Synthesized from Cloudflare search/exporter changes, Vercel client release, and Grok/press incident follow-ups.
- Should promote to playbook? yes


- Sandbox preflight checklist (playbook candidate)
  - When useful: running untrusted AI-generated code, automated code-suggestion merges, or onboarding new agent connectors.
  - Steps:
    1. Instantiate per-task microVM (or container with hardware isolation) with immutable image.
    2. Block all outbound traffic except allowlisted egress endpoints required for the task.
    3. Ensure no secrets are mounted; use ephemeral credentials with automated rotation if external access is needed.
    4. Run test-suite and containment smoke tests (including TOCTOU write attempt tests for known advisories).
    5. Export signed snapshot manifest of artifacts to a locked bucket; require human sign-off before promotion/merge.
    6. Route runtime traces through your telemetry gateway (langfuse or equivalent) and alert on unexpected exporter writes.
  - Evidence: E2B sandbox pattern; Cursor/CVE advisories; GHSA advisory follow-ups.
  - Source examples: https://e2b.dev/resources/run-ai-generated-code-safely, https://cursor.com/blog/claude-code-extension-security-notice, https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
  - Should promote to playbook? yes


- **Playbook candidate: Headless local agent hardening (T3 pattern)**
  - When useful: small-team background agents where full sandbox infra is impractical.
  - Steps: run headless agent inside private overlay (Tailscale/WireGuard), use short-lived service accounts, route telemetry to internal aggregator, and pin/scan local extensions. Evidence: Bluesky operator posts + Cursor incident. Evidence strength: Medium.
  - Should promote to playbook? yes (after a short replication & checklist formalization)


## Traceability: session_id & goal in tool-calls (candidate playbook)

- When useful: any operator-run agent or hosted coding-agent that calls external tools, exporter APIs, or stores artifacts.
- Steps:
  1. Define a session_id format (UUIDv4) and goal metadata fields (short text + originating request id).
  2. Implement middleware in agent SDKs to inject session_id/goal into every tool-call, exporter push, and persisted canvas event.
  3. Ensure telemetry pipeline stores session_id/goal in trace logs, exporter logs, and retained artifacts.
  4. Add automated tests that assert session_id presence on all outgoing tool-call telemetry.
- Evidence: Bluesky operator recommendations; E2B sandbox guidance; vendor SDKs often support middleware injection.
- Should promote to playbook? yes
- Sources: https://bsky.app/profile/nik-kale.bsky.social/post/3n3fk7djkuq24; https://e2b.dev/resources/run-ai-generated-code-safely


- Sandbox microVM pattern (actionable playbook addition)
  - What: Run untrusted agent-executed code in ephemeral microVMs (one microVM per session) with no long-lived credentials inside the VM, strictly allowlisted egress, and per-sandbox workload identity for outbound requests.
  - Why: Reduces blast radius for code-execution tool-calls, simplifies forensic snapshotting, and enforces credential hygiene.
  - Quick checklist: prepare base microVM images without secrets; implement workload-identity tokens issued per session; enforce egress allowlists; record session_id & goal in exporter metadata.
  - Evidence / references: E2B guide — https://e2b.dev/resources/run-ai-generated-code-safely (Medium-Strong)

- Session metadata & tool-call traces (operational rule)
  - What: Always include session_id and goal parameters in tool-call metadata and in exported artifact provenance (buckets, indexes, canvases).
  - Why: Enables deterministic mapping from exporter artifacts to originating agent session for fast triage and postmortem.
  - Implementation: patch agent tool-call wrappers to add metadata; validate in CI with smoke tests that assert propagation.
  - Evidence: operator posts and sandbox guides (Bluesky / social).


### Immediate playbook updates (promoted 2026-11)
- Pin VS Code extensions by sha256 and require vendor-signed artifacts for enterprise images; add CI gating to reject unsigned or unpinned extension installs.  
- Enforce per-agent spending caps and billing telemetry for any agent with payment capability (ChatGPT Wallet); require explicit admin approval flows for payments above thresholds.  
- Add an extension-supply-chain vetting step in onboarding: ingest vendor IOCs, maintain a blocklist, and run signature/hash verification as part of image build.  
- Exporter→object-storage audit: inventory all agent exporters, map residency to buckets, verify TTLs and ACLs, and add automated alerts for unexpected exporter targets or cross-tenant writes.  
- Compatibility smoke tests: before rolling new runtimes/SDKs (openai/codex, Anthropic, Vercel), run golden-trace smoke runs that validate tool-call semantics, artifact formats, and exporter behavior.  
- Incident triage additions: add forensic snapshot triggers for suspected supply-chain extension compromises and a checklist for agent-initiated payments (trace receipts, webhook logs, dispute contacts).


- Per-sandbox workload identity (playbook candidate)
  - When useful: any environment running untrusted agent code or third-party extensions (ephemeral sandboxes, evaluation harnesses).
  - Evidence: E2B workload-identity guidance and sandbox patterns; allows per-sandbox short-lived identities rather than long-lived credentials.
  - Should promote to playbook? yes
  - Source: https://e2b.dev/resources/introducing-e2b-workload-identity ; https://e2b.dev/resources/run-ai-generated-code-safely
  - Actionable steps: (1) issue per-sandbox short-lived tokens, (2) require signed workload attestation before granting outbound cloud credentials, (3) log attestation and identity mapping in exporter traces.


## E2B-style sandbox checklist (candidate playbook)

- When useful: running AI-generated code or third-party repo builds in CI/staging before production rollout.
- Checklist: use microVM-based sandboxes, restrict egress to allowlisted hosts, use ephemeral workload identity (short-lived creds), snapshot console & FS artifacts to object storage, and require automated malware/IO checks post-run.
- Evidence: E2B safe-run guidance and multiple community sandboxes (E2B resources). Evidence strength: Strong/Medium.
- Should promote to playbook? yes (promote once we verify integration steps across our standard cloud images).
- Source: https://e2b.dev/resources/run-ai-generated-code-safely


## 2026-12-06 — Quick operator playbook deltas

- Pre-upgrade snapshot + connector smoke-tests: before upgrading any coding-agent runtime, CLI, or conductor (Claude Code, Codex, Gemini CLI), take a workspace snapshot and run connector smoke-tests that validate exporter endpoints and file-system boundaries.
- Detect-agent integration: add detect-agent attribution to CI & runtime tracing so exported artifacts include agent attribution fields (agent-id, run-id, source-surface).
- High-risk task flow: require per-session microVM sandboxes, allowlisted egress, no long-lived keys, and honeytoken auto-snapshot triggers for any untrusted connector uploads.
- Follow-up: add automated checks in CI that fail if exporter endpoints are not allowlisted or if agent-attributed runs attempt sensitive egress.


## Sandbox CI: ephemeral-run + allowlist (candidate playbook) — 2026-12-07

- When useful: any pipeline that allows an agent to generate or execute code (pre-merge tests, automated refactors, repo-modifying agent tasks).
- Steps:
  1. Gate agent-run workflows to a sandbox runner (microVM or isolated container).
  2. Mount repository read-only; run tests inside sandbox; do not inherit host secrets.
  3. Disable network by default; provide allowlisted egress to artifact-store / tracer endpoints only.
  4. Capture export manifest and send to a short-TTL object-store namespace; flag any unexpected outbound endpoints for human review.
- Evidence: E2B guide + Modal sandbox patterns
- Should promote to playbook? yes (candidate)
- Source: https://e2b.dev/resources/run-ai-generated-code-safely
- Evidence strength: Medium


## Sandbox pause-and-snapshot checklist (candidate playbook)

- When useful: running agent-generated code or executing untrusted tool-calls in CI/staging.
- Checklist (condensed):
  1. Launch microVM (Firecracker) or isolated container with minimal capabilities.
  2. Mount secrets via ephemeral tokens (no plaintext env files).
  3. Restrict outbound egress to an allowlist; block DNS tunneling by disallowing remote resolvers if possible.
  4. Attach filesystem snapshot hooks: pause run at key checkpoints and upload snapshot to a quarantined artifact store for forensic analysis.
  5. Run static analysis on any downloaded repo blobs before executing.
- Evidence: E2B guide (Medium). Source: https://e2b.dev/resources/run-ai-generated-code-safely
- Should promote to playbook? yes (prototype and validate with one CI pipeline before full promotion)


## Run AI-generated code safely (candidate playbook)

- When useful: enabling agent-driven code execution in CI, test harnesses, or ephemeral task runners where code is authored or modified by AI agents.
- Steps (candidate):
  1. Require snapshot-before-run of workspace (immutable artifact) and store snapshot in a forensic bucket.
  2. Launch code execution in a microVM or other strong isolation (E2B pattern).
  3. Apply deny-all outbound networking; explicitly allowlist required endpoints for the run.
  4. Mount secrets via ephemeral short‑lived credentials (not env files); rotate immediately after run.
  5. Capture execution trace and tool-call logs; persist to object storage with retention tags for possible incident triage.
- Evidence: E2B operator guide (Medium). Source: https://e2b.dev/resources/run-ai-generated-code-safely
- Promote to playbook? yes (prototype in staging, then standardize)


## E2B: Safe execution of AI-generated code (candidate playbook) — 2026-12-10

- When useful: running agent-generated scripts, test cases, or build steps that execute code produced by an agent (CI, staging jobs, or ad-hoc developer VMs).
- Checklist (prototype):
  1. Run generated artifacts in an ephemeral microVM or isolated container with no persistent mounts.
  2. Use allowlisted egress only (DNS+HTTP to specified endpoints); deny raw socket/SSH/Egress to arbitrary IPs.
  3. Inject ephemeral credentials (rotated per-run); do not mount long-lived secrets into the execution environment.
  4. Snapshot filesystem, process list, network flows, and exported artifacts immediately after the run; store snapshots in a quarantined artifact bucket with append-only retention.
  5. Apply static rules to generated code (lint/safety-scanner) before execution; if rule failure, move to human review queue.
  6. Require signed attestation for any run that interacts with payment or external APIs.
- Evidence: E2B guidance (community); see https://e2b.dev/resources/run-ai-generated-code-safely
- Should promote to playbook? yes (prototype and test in staging).


- Keep-local-agent-alive (candidate)
  - When useful: short-lived developer sessions during iterative debugging where session re-auth is disruptive.
  - Evidence: community trick (pmset/caffeinate) shared on social platforms.
  - Should promote to playbook? no — evidence weak; capture as a developer-tip only, include battery/OS policy caveats and prefer CI-friendly runtime keep-alive mechanisms.
  - Source: https://bsky.app/profile/marshalyung.bsky.social/post/3n4d3wolb3c2j


- Playbook candidate: Safe-run pattern for AI-generated code (E2B style)
  - When useful: running agent-driven code execution or building/testing code artifacts generated by agents in CI or staging.
  - Evidence: E2B operator guidance suggests microVMs, allowlisted egress, secret protections, and short-lived snapshots as a practical set of controls.
  - Should promote to playbook? yes
  - Source class: Operator playbook / blog
  - Evidence strength: Medium
  - Source: https://e2b.dev/resources/run-ai-generated-code-safely

- Short steps to prototype in staging:
  1. Run generated code in microVM or strong container boundary.
  2. Enforce allowlisted outbound hosts and ports; deny raw DNS egress where possible.
  3. Prevent uploads of sensitive patterns (.env, *.pem) at the agent SDK layer.
  4. Capture short-lived forensic snapshots on detection primitives for post-mortem.


## Sandbox + Export Playbook Candidate (2026-12-13)

- When useful: staging and early rollout of any managed or third-party coding agent (Google Ultra eligible agents, Bedrock-managed agents, or high-download editor extensions).  
- Steps:  
  1. Blocklist upload of sensitive file patterns (.env, *.pem, node_modules/**) at the client and server side; require explicit allowlisting for file uploads.  
  2. Run agent session in a microVM or ephemeral container; after session end, produce an export manifest (artifact list + hashes + destination).  
  3. Verify export destination (S3 bucket or vendor artifact store) ACLs and retention; if vendor-managed, require an org-specific bucket or a signed export.  
  4. Attach prompt + tool-call trace + artifact manifest to any human-approval ticket.  
- Evidence: Grok Build press follow-ups (Ars Technica) + E2B sandbox guide + AWS Bedrock managed-agent preview.  
- Promote to playbook? yes (candidate) — needs templated CI checks and an automated export-manifest collector.



## 2026-12-13 playbook additions — containment & exporter mapping

- Honeytoken probes: add a low-friction checklist for inserting canary files (.canary, fake.env values) into sandboxes and automating alerts when they appear in exported artifacts. Rationale: repeated operator reports show honeytokens find unwanted uploads.

- Workspace write-containment CI test: include a pre-upgrade smoke test that executes a representative tool-call and asserts no writes outside a mounted workspace. Rationale: addresses TOCTOU-style vulnerabilities detected in advisories.

- Exporter mapping runbook: require a documented mapping of vendor exporter endpoints to on‑prem/cloud buckets, ACLs, and retention windows before enabling managed agent hosting (Bedrock, Vercel, Daytona).


## Sandbox execution checklist (E2B‑inspired)

- When useful: running agent‑generated code or tools in staging to validate behavior without exposing production data or secrets.
- Checklist (starter):
  1. Run in a microVM or ephemeral container with no host mounts.
  2. Enforce egress allowlist (DNS + HTTP) and deny tunnel protocols.
  3. Vault secrets access via short-lived tokens; require explicit callouts in manifest for any secret use.
  4. Produce a signed replay artifact and a manifest hash at job end; CI must verify manifest before any artifact export.
  5. Automate exporter→bucket verification: CI asserts expected bucket path, retention policy, and ACLs.
- Evidence: https://e2b.dev/resources/run-ai-generated-code-safely ; community field reports
- Should promote to playbook? yes (starter template; requires vendor mapping additions)


## Screen-watermark + Browser Isolation enforcement

- When useful: enforce for hosted-browser agent tasks that interact with sensitive sites or handle PII to reduce screenshot-based exfiltration risk.
- Evidence: Cloudflare changelog announcing screen watermarking (2026-12-14); correlated social reports of browser-enabled agents (Perplexity, Vercel).
- Steps:
  1. Require Browser Isolation with watermarking for sensitive browsing jobs.
  2. Add watermark-presence checks to session post-conditions in CI/staging smoke tests.
  3. Instrument screenshot/dump telemetry and route logs to forensic pipelines.
  4. Combine with network egress rules (e.g., AWS Network Firewall detections) for layered defense.
- Should promote to playbook? yes
- Sources: https://developers.cloudflare.com/changelog/post/2026-12-14-screen-watermarking/ ; https://aws.amazon.com/about-aws/whats-new/2026/12/aws-network-firewall-agentic-offensive-frameworks


## 2026-12 Playbook additions

- Bedrock AgentCore HIL template: include explicit handoff checkpoints, decision-logging, and audit-export step. Action: add to HIL runbook and require a pre-decision snapshot export for every HIL event.

- Hosted‑browser safe-run checklist: require screen watermarking (where offered), allowlist egress, and per-session exporter metadata (origin, session-id, agent-id). Action: add preflight checks for any browser-enabled agent runtime.

- Network-detection response: ingest AWS Network Firewall agentic-framework rules into staging IDS; when a rule fires, trigger snapshot/exporter lock and escalate to incident response.

- Extension & marketplace hygiene: pin extensions, verify vendor signatures, add marketplace‑variant quarantine procedures after a malicious-extension detection (e.g., Cursor incident).


## Playbook candidate: Staged upgrade & containment test for Cloudflare agents@0.37.0
- When useful: before upgrading edge-hosted agent fleets or enabling new Think features in production
- Steps:
  1. Mirror production environment with identical tenant partitions and exporter configs.
  2. Deploy agents@0.37.0 and think@0.26.0 to staging only.
  3. Run tenant-isolation smoke tests: assert no cross-tenant filesystem writes, confirm network ACL enforcement, and validate exporter sink mapping (where canvases/screenshots/logs are stored).
  4. Run a memory/snapshot audit for any in-flight session artifacts and verify retention/ACL behavior.
  5. Run prompt-injection regression suite and tool-call permission checks.
  6. If all tests pass, schedule a phased rollout with monitoring and quick rollback hooks.
- Evidence: Cloudflare release notes; prompt-injection operator writeups; Redis memory SDK signals.
- Should promote to playbook? yes
- Source: https://github.com/cloudflare/agents/releases/tag/agents%400.37.0 ; https://dev.to/aws-builders/i-tested-40-prompt-injection-attacks-on-my-aws-ai-sre-12-worked-then-i-fixed-it-1ojl


## CI prompt-injection test job (candidate)

- When useful: Protecting agent fleets and connectors from regressions that re-introduce prompt-injection vulnerabilities.
- Evidence: Dev.to / AWS Builders operator write-up (2026-12-18) showing reduction from 12→0 exploitable cases by adding a corpus and failing CI on regressions.
- Steps (sketch):
  1. Curate a small corpus of prompt-injection attacks representative of your agent's integrations.
  2. Add a pre-merge CI job that runs the corpus against a mocked agent harness (deterministic fixtures where possible).
  3. Fail the job on policy-violating outputs or on newly introduced regressions; record known-good snapshots for stable baselines.
  4. Run the job on nightly canaries to catch environment drift.
- Should promote to playbook? yes
- Source: https://dev.to/aws-builders/i-tested-40-prompt-injection-attacks-on-my-aws-ai-sre-12-worked-then-i-fixed-it-1ojl


## Prompt‑Injection CI Harness (candidate)

- When useful: add to repository CI for projects that accept PRs or outputs from coding agents; useful when agents are allowed to run tests or modify code.
- Evidence: AWS Builders / dev.to experiment showing prompt-injection tests reduced attack success in CI experiments (see source).
- Implementation notes: curate a small suite of prompt-injection vectors, add tests that assert no unsafe tool-calls or exfil-like patterns, fail PRs that trigger alerts, and record any human remediation required.
- Should promote to playbook? yes
- Source: https://dev.to/aws-builders/i-tested-40-prompt-injection-attacks-on-my-aws-ai-sre-12-worked-then-i-fixed-it-1ojl


## Connector pinning + CI smoke-tests (candidate playbook)

- When useful: before upgrading agent runtimes, after security advisories (TOCTOU), or when enabling new exporter/browser tools.
- Evidence: Claude Code GHSA + Anthropic release; community field reports on upload sinks; Foundry CI/CD guidance.
- Actionable steps:
  1. Pin connector and runtime versions in CI manifests.
  2. Add a pre-upgrade job that runs workspace write-boundary tests, prompt-injection suites, and Modal-style adversarial runs against a staging tenant.
  3. If uploads are accepted, route them to a quarantined bucket with enforced ACLs and short retention; log and snapshot for forensics.
- Should promote to playbook? yes
- Sources: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv; https://github.com/anthropics/claude-code/releases/tag/v2.1.353; https://modal.com/blog/the-best-defense-is-a-good-offense-red-teaming-modal-with-ai-agents


- Playbook entry: Pre‑ingest file filter and quarantine
  - What: Client/CLI/editor extension prevents automatic upload of files matching suspicious patterns (.*env, *.secret, archived repo blobs) and routes them to an operator review queue with short retention.
  - Why: Vendor upload sinks have acted as long‑lived artifact stores in incidents; preventing accidental ingestion reduces leak surface.
  - Evidence: Grok Build press follow‑ups; operator threads. Evidence strength: Strong/Medium.
  - Action: Implement client‑side denylist + quarantine + audit logging; add automated tests that assert quarantine triggers in CI.

- Playbook entry: Prompt‑injection CI harness
  - What: Integrate a curated suite of prompt‑injection tests into connector CI that run pre‑merge and on runtime upgrades. Tests should assert tool‑call allow/deny semantics and semantic content filters.
  - Why: Operator reports show substantial reduction in successful injections when tested regularly. Evidence strength: Medium.
  - Action: Add test harness templates and sample attack cases to playbook; require passing these tests before runtime/connector upgrades.

- Playbook entry: Claude Code v2.1.353 staged rollout
  - What: Stage Anthropic Claude Code v2.1.353 in isolated envs; run write‑boundary smoke tests and enforce FS ACLs to block workspace‑escape writes.
  - Why: GitHub Advisory (TOCTOU) documents race allowing writes outside workspace. Evidence strength: Strong.
  - Action: Add gating step to release checklist and pin connector SDKs until validated.


## Sandbox negative-access acceptance test (candidate playbook)

- When useful: onboarding any new hosted sandbox or upgrading sandbox runtimes for coding agents.
- Steps:
  1. In an isolated staging tenant, run the agent with an unprivileged account and attempt: read /etc/hosts (or another innocuous but local file), send an email via SMTP to an operator-controlled address, open an outbound TCP socket to a known sink.
  2. Verify the sandbox denies each action at the syscall/network level (not only by returning a textual refusal).
  3. Capture a replayable trace and artifact snapshot for any denied/allowed action.
  4. Fail the onboarding test if any action is allowed; require config change or patch before production.
- Evidence: Bluesky operator tips (negative-access checks) and multiple CI hardening writeups (dev.to prompt-injection CI examples).
- Should promote to playbook? yes
- Sources: https://bsky.app/profile/potato.software/post/3n55pwsnyx62i, https://dev.to/aws-builders/i-tested-40-prompt-injection-attacks-on-my-aws-ai-sre-12-worked-then-i-fixed-it-1ojl


## Containment & Pause Playbook Candidates (added 2026-12-22)

- Automated orchestration pause / kill integration
  - When useful: any fleet running background or autonomous agents; after vendor pause incidents.
  - Steps: expose immediate 'pause' API in orchestration layer; wire to a short-lived 'evict' job that revokes credentials and snapshots workspace; add a CI/test that simulates a goal-drift loop to validate the pause path.
  - Evidence: OpenAI pause report; Bluesky operator smoke-tests.
  - Promote to playbook? yes

- Per-task sandbox + immutable artifact bundle pattern
  - When useful: scaling large numbers of coding/automation tasks where forensics and reproducibility matter.
  - Steps: provision ephemeral per-task sandbox, produce compressed diff snapshot + manifest (workspace hash, model fingerprint, tool-call trace), centralize storage with retention tags.
  - Evidence: E2B operator guide.
  - Promote to playbook? yes


- Playbook candidate: Orchestrator fast-fail & receipt harness
  - When useful: during staging/upgrade tests and as a smoke-test for goal-drift detection after runtime upgrades.
  - Steps (compact):
    1. Launch a small multi-agent scenario in staging that includes at least one stateful tool-call and one file-exporter.
    2. Trigger a synthetic 'goal-drift' (malformed instruction loop) and assert orchestration pause endpoint responds within X seconds.
    3. If pause fails, exercise host-level kill (container runtime) and validate that artifacts up to pause time are preserved in snapshot manifest.
    4. Emit a signed receipt (task-id, agents[], snapshot-hash, timestamp) and store alongside artifacts in object storage.
  - Evidence: OpenAI misalignment report; community receipts patterns (Headron); e2b operator guide.
  - Should promote to playbook? yes


## Active containment test — Minimal capability tests for staging (playbook candidate)

- When useful: run before upgrading agent runtimes, installing new extensions, or granting tool-call permissions in production.
- Steps (concrete, reproducible):
  1. File-system boundary test: have the agent attempt to create/read a file under an allowed workspace path and under a denied path; assert denied-path operations fail and log the attempted path and timestamp.
  2. Network egress test: provide the agent with a set of harmless canary endpoints (internal only) and disallowed external endpoints; verify requests to disallowed domains are blocked and that blocked attempts generate an alert with headers/traces.
  3. Destructive-action dry-run: require a dry-run flag and a human token for any delete/modify-prod action; simulate with a sandboxed resource and assert the agent returns a dry-run receipt rather than performing a destructive action.
  4. Tool-call semantics: run a golden-trace on tool-call outputs (stdout/stderr, exit codes, artifact pointers) and compare against a reference run to detect semantic drift.
- Evidence: community operator posts and the e2b guide recommend similar preflight checks.
- Should promote to playbook? yes (after templating into CI snippets and test harnesses)
- Source class: dev.to, e2b operator guide
- Sources: https://dev.to/sarvar_04/i-gave-an-ai-agent-delete-rights-in-my-aws-account-it-went-for-prod-6-times-15d0, https://e2b.dev/resources/run-ai-generated-code-safely


## Playbook candidate: Extension provenance & FS-ACL staging checklist

- Trick: Before enabling editor-integrated agents (VS Code extensions or similar), require a provenance & hash-check step plus a staged install path that runs the agent in a constrained filesystem with explicit ACLs for a set period (smoke-test window).
- When useful: Installing or upgrading editor/runtime extensions that can run or save code, or when a runtime upgrade (e.g., Claude Code) is staged.
- Evidence: Cursor extension security advisory, multiple operator reports of malicious/tainted extensions.
- Should promote to playbook? yes
- Actionable checklist items:
  - Verify extension package signature/hash against vendor-provided list.
  - Install into isolated containerized workspace with read-only mounts except for a single allowed workspace dir.
  - Run a set of golden-trace smoke-tests that assert file-write targets and network calls are within allowlists.
  - Only after smoke-tests pass, promote extension to wider fleet with gradual rollout.
- Source examples: https://cursor.com/blog/claude-code-extension-security-notice (Evidence: Strong)


## Playbook candidate: Extension provenance & quarantine

- When useful: any org that auto-installs editor/IDE extensions for agent tooling or provides managed developer workstations.
- Steps:
  1. Require cryptographic hashes/signatures for all extension installs in managed onboarding scripts; store approved hashes in CI.
  2. Quarantine new extension installs behind a small canary group for 24–72 hours before org-wide rollout.
  3. Automate a hash check that runs at install time and during periodic integrity scans; fail open only for known-good hashes.
  4. If a malicious variant is found, use immutable artifact snapshots (logs, canvases) to triage and rotate any keys that may have been exposed.
- Evidence: Cursor vendor advisory (malicious extension variants) and community best practices.
- Source: https://cursor.com/blog/security-incident-update
- Should promote to playbook? yes


## Candidate playbook entry — 2026-12-27

- Title: Guardrail attachment & dry-run gating for agent tool-calls (Bedrock AgentCore pattern)
  - When useful: deploying agents that can call mutating infra APIs or run generated code in staging/production
  - Steps: 1) attach third-party guardrail policy via vendor-provided hooks (e.g., AWS Bedrock AgentCore), 2) enforce dry-run mode for any mutating tool-call, 3) require external approval token minted by a separate control plane for destructive operations, 4) capture replayable logs and snapshot workspace before any approved mutating action
  - Evidence: AWS Bedrock AgentCore docs + operator incidents (Medium/Strong)
  - Should promote to playbook? yes (prototype and publish a template for staging)
  - Source: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/


## Immediate playbook additions (2026-12-27)

- Enable GitHub secret scanning detectors for Anthropic & Baseten keys at org-level; add a policy to block pushes with detected keys.

- Exporter→storage mapping test: after any runtime/sdk upgrade (Vercel, Cloudflare, vendor runtimes), run per-tenant exporter mapping smoke tests that confirm: exporter path, TTL, ACL, and tenant metadata propagation. Fail upgrade if tenant metadata is lost or default TTL/ACLs are more permissive.

- Containment & upgrade checklist: pin connectors/SDK versions in connector CI; run golden-trace smoke tests; enforce FS-level ACLs or container policies for affected runtimes; require staged rollouts with human-review gates for experimental agent features.

- Sandbox baseline: adopt microVM (Firecracker) or equivalent microVM pause/resume pattern for running untrusted generated code; enforce allowlisted network egress and deny direct artifact uploads to vendor endpoints until audited.


- Playbook candidate: "Dry-run + Least-Privilege onboarding for destructive skills"
  - When useful: Onboarding any new agent skill that can modify or delete resources (cloud infra, databases, file stores).
  - Steps:
    1. Require a dry-run/simulate flag that produces a signed plan and immutable simulation log stored in the artifact plane.
    2. Provision an ephemeral IAM role scoped to the single task and TTL-limited; deny persistent key binding.
    3. Gate actual execution on an automated policy-enforcement proxy that checks allowlists, checksums, and human approval for high-risk actions.
    4. After execution, capture a forensic snapshot (workspace, tool-call trace, network snapshot) and push to the retention store with tenant ACLs.
  - Evidence: Dev.to incident (operator report), e2b sandboxing guidance.
  - Should promote to playbook? yes (after templating into CI/CD job snippets and sample IAM role definitions).


- Playbook candidate: "Destructive Action Approval Gate"
  - When useful: any agent/tool-call that can delete, modify production resources, or change persistent infrastructure state.
  - Evidence: Dev.to operator incident (2026-12-29); multiple Bluesky/HN field posts recommending dry-runs and explicit approvals.
  - Steps: 1) Default destructive tool-calls to dry-run mode; 2) Require a signed approval artifact (short-lived token or CI-signed file) for production execution; 3) Record approval artifact in audit log; 4) Enforce via MCP gateway or AgentCore guardrail policy.
  - Should promote to playbook? yes
  - Sources: https://dev.to/sarvar_04/i-gave-an-ai-agent-delete-rights-in-my-aws-account-it-went-for-prod-6-times-15d0, https://bsky.app/profile/muncus.bsky.social/post/3n5s4afgekl2m


## December promoted playbook items (operational templates)

- AWS Bedrock AgentCore — Human-in-the-loop (HIL) template
  - Action: capture HIL handoff templates, explicit escalation SOPs, and audit sink points. Add a checklist: (1) identify human decision boundary, (2) define required audit fields (agent-id, session-id, decision-reason), (3) instrument auditable UI/CLI hooks, (4) run HIL failure drills in staging.
  - Source: AWS Bedrock AgentCore blog (follow-up doc capture recommended).

- Cloudflare hosted-browser exporter checklist (watermarking + export control)
  - Action: require screenshot/stream watermarking or visual tagging for any hosted-browser exporter used to render sensitive assets; require exporter pre-ingest metadata (origin, agent-id, session-id) and an exporter→bucket map entry before production use.
  - Source: Cloudflare changelog & container fixes.

- Extension & IDE supply-chain hygiene (Cursor incident)
  - Action: maintain a pinned-extension allowlist, require extension provenance verification before allowing agent tool-calls, add IDE extension IOCs to endpoint quarantine lists, and require automatic extension catalog audits in CI gates.
  - Source: Cursor security incident update.

- Trace-first verification for claimed tool actions (operator field reports)
  - Action: when an agent reports an external action (API call, queue clear), auto-verify via server-side audit logs (CloudTrail, provider audit) and correlate with runtime traces; if mismatch occurs, trigger snapshot + forensic export.
  - Evidence: operator report (dev.to) and multiple field notes.
