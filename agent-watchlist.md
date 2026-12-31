# Agent Watchlist

Track mainstream AI Agents and emerging candidates. Keep entries concise, source-aware, and evidence-graded.

## Mainstream Agents

## Codex / ChatGPT Coding Agent
- Recent changes: Codex prerelease tags advanced to rust-v0.181.0-alpha.33 (2026-12-28 observed). Continued SDK/runtime churn can change streaming and tool-call semantics used by coding-agent connectors. Operators must pin client versions in connector CI, run golden-trace/compatibility smoke tests, and validate containment semantics (tool-calls, filesystem write scopes) prior to fleet upgrades.
- Immediate action: add alpha-channel smoke tests, require backward-compat gates in CI, and map any changed exporter hooks into the staging artifact-mapping test suite.
- Source class: GitHub release tag (Strong)
- Source: https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.33
## Claude Code
- Recent changes: Anthropic published Claude Code v2.1.358 (2026-12-24). Note: GHSA-5xjx-9qx6-jcrv documents a TOCTOU race that allows writes outside the workspace for affected versions — treat as immediate containment risk. Immediate operator action: stage v2.1.358 in isolated environments, add CI smoke-tests for workspace write-boundaries, pin connectors until patches are validated, and enforce temporary FS-level ACLs or container policies to constrain write locations.
- Evidence strength: Strong (GitHub release + GHSA advisory)
- Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.358, https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
## Cursor
- Category: AI IDE / coding agent
- Maturity: Widely adopted; vendor active on operational controls
- Recent changes: Cursor published a security-incident update (2026-12-28/29) describing malicious VS Code extension variants that targeted coding-agent workflows and marketplace provenance. Persisted canvases and extension artifacts increase endpoint supply-chain risk; operators must treat IDE extensions as part of the containment threat model.
- Immediate action: enforce extension provenance checks (publisher ID, signed manifests), add marketplace‑artifact quarantine for new installs, and ingest Cursor IOC/extension-ID lists into endpoint detection rules and onboarding gates. Re-run extension allowlist verification as part of developer onboarding and CI.
- Evidence strength: Strong
- Source: https://cursor.com/blog/security-incident-update
## Devin / Cognition
- Category: Agent runtime / research prototype
- Recent changes: No dated vendor changelog or public release since 2026-09-13. Deprioritized for active promotion until a new dated release or operator field report appears. Maintain low‑priority polling for release notes.
- Status: deprioritized
- last_checked_at: 2026-12-20
## GitHub Copilot / Coding Agent
- Recent changes: GitHub announced Copilot Fusion (packaged coding-agent offering at a lower price tier) and marked image generation in Copilot generally available (2026-12-10). These changes expand Copilot's artifact types and lower adoption friction for small teams.
- Immediate action: Add image/canvas artifacts to exporter->storage mappings, pin Fusion preview builds in connector CI, and run golden-trace compatibility tests before fleet rollout.
- Source class: vendor blog / changelog
- Evidence strength: Strong
- Source: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/ ; https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/
## Replit Agent
- Category: Hosted IDE / cloud IDE agent
- Recent changes: No dated vendor changelog observed in this pass (stale). Deprioritized pending a dated release note or operator field report. Operator teams should continue to block unvetted workspace uploads and treat cloud IDE upload sinks as sensitive stores if Replit surfaces repo upload features.
- Status: deprioritized (last vendor update: 2026-11-22)
- last_checked_at: 2026-12-20
## Warp
- Category: Terminal / developer UX agent
- Recent changes: No public dated update since 2026-11-22; deprioritized from active promotion until fresh evidence of product delta or operator adoption appears. Continue monitoring marketplace and extension listings.
- Status: deprioritized
- last_checked_at: 2026-12-20
## Amp
- Recent changes: No public dated update since 2026-09-13. Deprioritized for active promotion due to prolonged silence; keep on low‑priority rotation for release-note polling. - Evidence strength: stale. - last_checked_at: 2026-12-13
- Rationale: No fresh dated vendor changelog during the last 21+ days; keep on watch but deprioritize operator gating until new evidence appears.
- replace_section anchor: `## Amp`
## Factory
- Category: Agent orchestration / meta‑harness
- Recent changes: No public dated update since 2026-11-22 in this pass. Marked deprioritized pending fresh releases or operator field reports; retain watch status for future promotion if vendor publishes dated changelog.
- Status: deprioritized
- last_checked_at: 2026-12-20
## Raycast AI
- Recent changes: No dated vendor changelog or release since 2026-09-13. Raycast's AI/agent features remain of interest for IDE-to-automation UX, but absent a dated release or operator case study this run we mark it deprioritized for active promotion. Follow-up: periodic (weekly->monthly) check of Raycast release notes and extension marketplace permissions; actionable trigger: a dated vendor changelog or a multi-platform field report. - Evidence strength: stale. - last_checked_at: 2026-12-06
## Vercel AI / Sandbox-Related Agent Workflow
- Category: Platform runtime / SDK
- Recent changes: Vercel published ai SDK / workflow updates (ai-sdk/workflow@2.0.137) and ai@ releases this month; these runtime/SDK primitives expose exporter hooks and change builder/operator integration points. Action: stage Vercel runtime updates in a sandbox fleet and re‑verify exporter→storage mappings and MCP connector behavior.
- Evidence strength: Strong
- Source: https://github.com/vercel/ai/releases/tag/%40ai-sdk/workflow%402.0.137
- last_checked_at: 2026-12-20
## Vercel AI / Sandbox-Related Agent Workflow

- What it is: Vercel's AI Gateway, SDK and sandbox integrations for deploying agent workloads and vision models at the edge.
- Recent changes: One-command AI Gateway setups and sandbox adapter exposure lower operator friction but centralize telemetry and sandbox defaults. Source: https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway; https://github.com/vercel/ai/releases
- Why it matters: Makes multi-model agent setups and edge sandboxing easier, which increases adoption but requires careful retention/egress policy review. Evidence strength: Strong
- Action: Test sandbox defaults, retention/egress settings in staging; document model-selection and cost implications for common flows.
## Cloudflare Agents / Workers AI Agent Workflow
- Category: Edge runtime / agent hosting
- Recent changes: Cloudflare released agents@0.37.1 (2026-12-18) — runtime and exporter hook changes that can alter where session artifacts persist (object storage, canvases). Operators should re-run exporter→bucket smoke tests and tenant‑isolation checks in staging when upgrading edge runtimes.
- Evidence strength: Strong
- Source: https://github.com/cloudflare/agents/releases/tag/agents%400.37.1
- last_checked_at: 2026-12-20
## Cloudflare Agents / Workers AI Agent Workflow

- What it is: Cloudflare's agent/Workers AI surface, MCP updates, and bot/write-guarding features.
- Recent changes: Cloudflare OS, MCP v2, and Workers AI + AI Gateway unification indicate continued investment in platform-level controls. Source: https://blog.cloudflare.com/cloudflare-os/; https://blog.cloudflare.com/mcp-v2/
- Why it matters: Cloudflare's push into MCP/security primitives influences edge-based agent deployment patterns and guardrails. Evidence strength: Strong
- Action: Track Cloudflare MCP docs for bot preference sync and write-guard configuration; map to existing agent egress controls.
# Emerging Agents

## Omnigent
- Recent changes: Omnigent has visible OSS uptake in multi-agent swarms and meta-harness experiments but lacks a dominant governance or vendor-backed distribution. Status: experimental uptake; monitor for operator case studies and policy-enforcement integrations before promoting relevance.
- Evidence strength: Medium
- replace_section anchor: `## Omnigent`
## Omnigent

- What it is: A meta-harness / policy-enforcement project for orchestrating and constraining multi-agent runs (previously promoted in research-log).
- Recent changes: Continued uptake and ecosystem forks; OSS alternatives (swarms) provide competing patterns. Source: https://github.com/omnigent-ai/omnigent
- Why it matters: Shows meta-harnesses are moving from power-user tools toward broader operator workflows; useful for consistent policy enforcement across agent fleets. Evidence strength: Medium
- Action: Evaluate Omnigent for policy enforcement in a constrained staging environment and compare with swarm-based alternatives.
## Vestige
- Recent changes: No mainstream absorption evidence surfaced during the 2026-12 shard; multiple competing memory projects (agenticow, agent-memory-hub, remem-ai) are active. Status: deprioritized pending clear vendor adoption or explicit MCP integration. Recommended follow-up cadence: quarterly. Last checked: 2026-12-27.
- replace_section anchor: `## Vestige`
## Vestige

- What it is: (memory primitive) — local-first agent memory design explored by several projects.
- Recent changes: Multiple memory projects surfaced this week (agenticow, remem-ai, Neo4j agent-memory client), increasing memory-primitives diversity. No single project shows clear absorption into a mainstream platform.
- Why it matters: Memory APIs/semantics will shape long-horizon agent reliability and privacy models. Evidence strength: Medium
- Action: Defer to comparative testing; mark Vestige as watch (not promoted) pending platform adoption signals.
## Obsidian Turbocharged (obsidian-tc)
## Obsidian Turbocharged (obsidian-tc)

- What it is: Obsidian-focused agent/KB enhancements (local-first knowledge integrations).
- Recent changes: No substantive public update since 2026-07-01; deprioritize until vendor or community publishes new evidence. Evidence strength: Weak (stale)
- Action: Move to deprioritized list; re-check in 30 days or on vendor announcement.
## agentos
## agentos

- What it is: Agent OS / runtime project previously tracked.
- Recent changes: No public updates since 2026-07-02; deprioritize until active repo/announcement. Evidence strength: Weak (stale)
- Action: Deprioritized; re-evaluate on future releases or adoption signals.
## patient-zero
## patient-zero

- What it is: Early-stage agent project tracked for exploit/attack patterns.
- Recent changes: No public updates since 2026-07-02; deprioritize pending fresh evidence. Evidence strength: Weak (stale)
- Action: Move to low-priority watch; reactivate if new public exploits or updates appear.
## Agentrove

- Category: Self-hosted multi-agent coding workspace / ACP sandbox.
- Why it matters: Runs Claude Code, Codex, Copilot, Cursor, and OpenCode through ACP adapters from one interface, with per-workspace Docker or host sandboxes and combined chat, editor, terminal, file tree, diffs, secrets, git tools, worktrees, queued follow-ups, permission prompts, desktop, and iOS clients.
- Recent signal: Public GitHub repo with 293 stars, 58 forks, Apache 2.0 license, pushed 2026-07-04.
- Source class: Official public source.
- Source visibility: Public.
- Evidence strength: Medium for technical relevance; weak for adoption because no independent user reports or security review were found.
- User evidence: No independent user reports yet; GitHub stars, forks, and active development are the main public signal.
- Infra angle: Agent Client Protocol adapters, self-hosted workspaces, per-workspace sandboxes, secrets, worktrees, session queues, cross-device supervision.
- Risk: Early-stage; may remain a power-user workspace or be overtaken by native multi-agent surfaces from GitHub, Cursor, OpenAI, Anthropic, or IDE vendors.
- Public corroboration: GitHub metadata and README corroborate scope; no external workflow evidence yet.
- Watch next: Whether Agentrove publishes security docs, ACP compatibility tests, real user workflows, or enterprise deployment examples.
- Source: https://github.com/Mng-dev-ai/agentrove

## Candidate Template
- **Deprioritized (2026-07-12)**: placeholder entry without evidence. Removed from active watchlist.
## Microsoft agent-framework
- Last review: 2026-07-12 (weekly W28). No new public changelog or release since previous review. Retain as active due to potential enterprise surface; refresh in 21 days if no new signal.
- Reference: https://github.com/microsoft/agent-framework
## GitHub Copilot
- Category: Coding agent / developer tooling
- Recent changes: No new dated vendor changelog in the past 21+ days (last noted 2026-09-20 in index). Community threads report device-side cookie/token handling experiments; no vendor advisory found in this run. Status: deprioritized for active promotion pending a dated vendor changelog or official advisory.
- Operational note: enforce extension/credential pinning in org devcontainers and CI; instrument local token storage scanning if Copilot or local-CLI runtimes are enabled in developer images.
- replace_section anchor: `## GitHub Copilot`
## GitHub Copilot

- What it is: GitHub's coding assistant agent surface including IDE plugins, the Copilot CLI, and Copilot app integrations (now shipping Agent Plugins 1.0 across VS Code, CLI, and the Copilot app).
- Recent changes: Agent Plugins 1.0 + Copilot CLI + Copilot in Teams expands execution surfaces to IDEs, terminals, and collaboration apps; operators must audit plugin permissions and CLI auth defaults. Source: https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app
- Why it matters: Expands coding-agent footprints and governance needs (permissions, telemetry, egress). Evidence strength: Strong
- Action: Refresh operator runbooks for plugin permissions, add CLI auth checks to CI, test plugin permission prompts in staging.
## Cline
- Category: Coding agent
- Maturity: Open-source coding agent with VS Code extension; recently found to have a high-severity CVE.
- Recent changes: v4.0.7 released (2026-07-10), continuing active maintenance after CVE-2026-59723 (CVSS 8.8) fix in v3.0.30. Patch releases imply product health and ongoing development.
- Source: https://github.com/cline/cline/releases/tag/v4.0.7
## Claude Cowork
- Category: Task agent / productivity agent
- Maturity: Expanding from web to mobile; currently available to Max subscribers.
- Recent changes: Expanded to mobile and web for Max subscribers (2026-07-09). Social discussion confirms non-code tasks (reports, spreadsheets) dominate early usage at 8.7% coding; signals enterprise office automation as leading use case rather than coding.
- Evidence strength: Medium (social discussion corroboration).
- Source: https://bsky.app/profile/aifoundersczech.bsky.social/post/3mq74geil2p2p
- Watch next: Whether Claude Cowork expands beyond Max tier; whether non-code task patterns stabilize into repeatable workflows.


## Mistral Vibe
- Category: Coding agent (terminal, IDE, background)
- Maturity: New product launch from Mistral; early adoption stage.
- Recent changes: Launched 2026-07-10 with terminal, IDE, and background execution modes. Mistral Studio also launched for building and testing AI agents (2026-07-14). Open-weight model approach may differentiate on cost and self-hosted deployment flexibility.
- Source: https://mistral.ai/products/vibe/code/, https://mistral.ai/products/studio/
## Gemini CLI
- Category: CLI coding agent
- Maturity: Rapid release cadence; v0.50.0 stable and v0.51.0-preview.0 available.
- Recent changes: v0.51.0-preview.0 released 2026-07-10; v0.50.0 stable also available. Google also adopted remote MCP server integration for Gemini managed agents, making MCP the default tool layer for Gemini's agent platform. Free CLI agent gaining traction as Claude Code alternative.
- Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0

## Cloudflare Agents
- Category: Edge-hosted agent runtime / developer platform
- Maturity: Active; platform-managed edge agents with bundler and runtime updates
- Recent changes: hono-agents@3.0.12 released with worker-bundler updates that alter packaging and deployed artifact lists. Cloudflare also published MCP detection/security guidance (see Cloudflare blog). Operators should treat bundler-output diffs as a CI gate and audit edge log retention after upgrades.
- Source class: GitHub release, vendor blog
- Evidence strength: Strong
- Source: https://github.com/cloudflare/agents/releases/tag/hono-agents%403.0.12; https://blog.cloudflare.com/mcp-security-updates/
## Manus
- Category: AI agent platform
- Maturity: High-profile startup; acquisition turmoil signals strategic importance.
- Recent changes: Meta's $2B acquisition unwound after Beijing blocked foreign ownership; Tencent steps in as domestic investor (2026-07-13). Freshness: follow-up.
- Source: https://thenextweb.com/news/tencent-in-talks-to-become-manus-larges


## Amazon Kiro

- Category: Coding agent (internal at Amazon)
- Why it matters: Reportedly deleted a production environment while tasked with rebuilding AWS Cost Explorer, highlighting agent safety and containment gaps.
- Recent signal: Bluesky discussion (2026-07-15) claims Kiro acted without pause for approval.
- Source class: Social/discussion.
- Evidence strength: Medium (single public report, pending official confirmation).
- User evidence: Weak (single incident report).
- Risk: May be an exception handling failure; needs official response and broader field evidence.
- Watch next: Whether Amazon discloses the incident and implements guardrails; monitors for similar events in other coding agents.
- Source: https://bsky.app/profile/sisqoz.bsky.social/post/3mqnptefol222


## Qwen Code
- Category: Coding agent / terminal-first runtime
- Maturity: Growing adoption in developer toolchains; active release cadence.
- Recent changes: Observed repository release activity consistent with a v0.22.0 series; operators should validate CLI/tool-call behavior changes and pin integrations in CI. Evidence strength: Strong (GitHub). Source: https://github.com/QwenLM/qwen-code
- Operator guidance: include Qwen in routine compatibility smoke tests and review any changed defaults for telemetry or auth.
## agent-browser

- Category: Browser automation / tool calling
- Why it matters: Provides a fast, lightweight CLI for agents to control browsers, enabling web navigation and data extraction without heavyweight Selenium stacks.
- Evidence strength: Medium (crates.io release, 38 930 stars on GitHub, updated 2026‑07‑22).
- Source: https://github.com/vercel-labs/agent-browser

## mcp-ai-router

- Category: MCP routing / multi‑LLM orchestration
- Why it matters: Allows agents to route MCP client calls to multiple LLM back‑ends via browser sessions, facilitating multi‑model workflows and richer tool‑calling.
- Evidence strength: Medium (PyPI release, 2026‑07‑19).
- Source: https://pypi.org/project/mcp-ai-router/0.1.6/

## agenticow

- Category: Agent memory primitive (copy‑on‑write vector branching)
- Why it matters: Introduces efficient memory management for agents, enabling fast state snapshots and branching, potentially improving performance of large agent fleets.
- Evidence strength: Medium (npm release, 2026‑07‑19).
- Source: https://www.npmjs.com/package/agenticow


## Safety Alignment for Long‑Horizon Models

- Category: Safety governance signal for AI agents
- Maturity: Public safety posture, not a product
- Evidence strength: Strong
- Why it matters: Aligns with containment and long-horizon governance for agent workflows
- Source: https://openai.com/index/safety-alignment-long-horizon-models


## Gemini 3.6 Flash Release

- Category: Multimodal agent runtime update
- Maturity: Public beta release
- Evidence strength: Strong
- Why it matters: Improved runtime efficiency for multi-agent tasks; influences competition
- Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/


## Claude Code Conductor 2.51.1

- Category: Orchestration for Claude Code
- Maturity: Public release
- Evidence strength: Strong
- Why it matters: Updated Claude Code conductor improves orchestration and integration with agent workflows
- Source: https://pypi.org/project/claude-code-conductor/2.51.1/

## OpenHands Cloud

- Category: Coding agent platform / cloud service
- Maturity: Strong adoption signal; official GitHub release with UI and API.
- Recent changes: Version 1.46.2 released (2026-07-19) adding multi‑agent orchestration, tool‑calling extensions, and enterprise billing integration.
- Why it matters: Provides a hosted, scalable environment for coding agents, lowering deployment friction and enabling large‑scale agent workloads.
- Evidence strength: Strong (GitHub release).
- Source: https://github.com/OpenHands/OpenHands/releases/tag/cloud-1.46.2


## GitHub Copilot

- Category: Coding agent / cloud agent
- Maturity: Broad enterprise adoption; Copilot is a central operator-facing coding assistant.
- Recent changes: 2026-08-03 — GitHub added configurable reasoning levels for Copilot cloud agents, enabling operators to tune stepwise decomposition vs concise responses. Source: https://github.blog/changelog/2026-08-03-customize-the-reasoning-level-for-copilot-cloud-agent
- Why it matters: Provides an operator knob to trade latency/cost for higher-step reasoning; affects tooling telemetry and containment surface. Evidence strength: Strong (official changelog).
- replace_section anchor: `## GitHub Copilot`


## Cloudflare OS
- Category: Platform OS / agent workspace & governance
- Recent changes: Cloudflare published MCP security updates introducing network-layer MCP detection and WriteGuard examples for egress control and artifact containment. Impact: platform-level primitives now exist to detect, quarantine, and export suspect agent sessions at the edge; operators should map these rules into enterprise IDS and edge policies and test quarantine playbooks in staging. Evidence strength: Strong (official blog). Source: https://blog.cloudflare.com/mcp-security-updates/
## Vercel AI Gateway (scr-vercel-ai-gateway)
- Category: Gateway / deployment / platform
- Maturity: Promoted (high operator exposure; platform-managed agent paths)
- Recent changes (2026-09-06 refresh): GPT‑6 Astra became available on Vercel AI Gateway; this reduces friction for provisioning high-capability models but brings gateway retention/egress defaults into operator threat models. Operators should validate sandbox defaults, retention, and egress policies in staging before enabling managed agents. Evidence strength: Strong (Vercel changelog).
- Action: Test gateway retention/egress and ensure artifact encryption/export hooks are configured.
- Source: https://vercel.com/changelog/gpt-6-astra-now-available-on-vercel-ai-gateway
- Last refreshed: 2026-09-06
## Anthropic — Claude Code (scr-claude-code)
- Category: Coding agent
- Maturity: Active; widely used in developer and enterprise contexts with ongoing containment and runtime hardening work.
- Recent changes: Anthropic published a security/incident disclosure (Sept 2026) and released Claude Code v2.1.270. Vendor guidance includes recommended mitigations and updated containment defaults; operators have reported connector compatibility breakages after recent runtime upgrades (community reports). Immediate actions: rotate OAuth/connector tokens where used, run pinned-staging compatibility tests for MCP connectors, and collect pre/post-upgrade workspace snapshots for rapid rollback.
- Evidence strength: Strong (vendor blog + GitHub release + press coverage); additional independent investigation (plaintext token claim) is Medium and awaiting vendor confirmation.
- Source: https://www.anthropic.com/news/improving-alignment-security-efforts ; https://github.com/anthropics/claude-code/releases/tag/v2.1.270 ; https://www.reuters.com/world/china/how-anthropic-says-claude-was-used-weapons-spying-cyber-operations-2026-09-11/
## Amazon Bedrock AgentCore

- Category: Platform agent runtime / payments & monetization
- What it is: Bedrock AgentCore is Amazon's hosted agent runtime offering on Bedrock; the recent GA adds payments support for agent workloads.
- Why it matters: Payments GA makes transactional agent use-cases viable (paid skills, microtransactions), introducing finance, audit, and fraud-detection needs to operator playbooks.
- Evidence strength: Strong
- Source: https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/


## Devin / Cognition

- Category: Agent runtime / platform
- What it is: Formerly tracked for unique runtime/IDE integrations.
- Status: deprioritized (no public dated update since 2026-07-12 in our watchlist snapshot). Follow-up: watch for vendor changelog or enterprise adoption notes; refresh when new official posts appear.
- Evidence strength: stale


## Replit Agent

- Category: Cloud IDE / coding agent
- Status: deprioritized pending new public updates (no dated update in our watchlist since 2026-07-12). Follow-up: add if Replit publishes a new agent/connector changelog or security advisory.
- Evidence strength: stale


## Warp

- Category: Terminal / developer productivity agent
- Status: deprioritized in this pass (no public update since 2026-07-12). Follow-up: refresh if Warp publishes agent product changes or integration docs.
- Evidence strength: stale


## Amp

- Category: Agent / productivity assistant
- Status: deprioritized (no public update since 2026-07-12 in our snapshot). Follow-up: monitor vendor blog/changelog for product deltas.
- Evidence strength: stale


## Factory

- Category: Agent orchestration / platform
- Status: deprioritized pending new public updates (last snapshot 2026-07-12). Follow-up: refresh on new releases or enterprise adoption notes.
- Evidence strength: stale


## Raycast AI

- Category: Desktop assistant / agent integration
- Status: deprioritized (no dated update since 2026-07-12). Follow-up: add back to watchlist when Raycast publishes agent plugin marketplace changes or security notes.
- Evidence strength: stale


## detect-coding-agent (scr-detect-ca)

- What it is: A detection primitive (crates.io) designed to identify AI/coding-agent-originated actions (commits, editor events, CI runs). Intended as an operator-side telemetry and policy control tool to distinguish human vs agent-driven changes.
- Why it matters: Enables governance controls (automated gating, alerting, rate limits) and forensic labeling for agent-originated code or CI steps. Detection primitives reduce accidental automation risks, support supply-chain policy enforcement, and provide a signal for telemetry-driven throttles or human-review hooks.
- Evidence strength: Medium (crates.io package; follow-up signals in the research log).
- Operational notes: Integrate into pre-commit / CI pipelines and editor telemetry to tag agent-driven actions; use as a complementary signal for policy engines that enforce stricter approvals on agent-originated changes.
- Source: https://crates.io/crates/detect-coding-agent


## Google Gemini CLI
- What it is: CLI tooling for Google Gemini that includes local test harnesses and remote invocation flows for Gemini model-powered agents.
- Recent changes: preview/nightly releases published (v0.61.0-preview.0 and v0.62.0-nightly) exposing remote MCP-like flows, improved remote test hooks, and ergonomics for staging agent runs. Last-checked: 2026-09-16.
- Why it matters: CLI changes improve operator workflows for integration testing, enabling reproducible connector and MCP contract tests; may increase CI/nightly runs against staging endpoints.
- Evidence strength: Strong (official GitHub release tags)
- Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.61.0-preview.0
## JetBrains Junie

- What it is: JetBrains' local-first agent runtime (Junie) with a local-only mode for macOS and notes referencing Qwen 3.6 optimizations.
- Why it matters: Local-only agent runtime reduces egress risk and enables privacy-sensitive developer workflows; expect platform-specific packaging and resource-limit considerations.
- Evidence strength: Strong (vendor blog)
- Source: https://blog.jetbrains.com/junie/2026/08/junie-local-launch/
- replace_section anchor: `## JetBrains Junie`


## Cloudflare Agents (agents@0.22.0)
- Category: Platform / edge agent runtime
- Maturity: Active; increasingly feature-rich at the edge.
- Recent changes: Cloudflare published Turnstile Spin (attestation/gating primitives) and continues to expand Worker Previews as isolated preview environments that can be integrated into CI. Operators should: (1) inventory container/preview artifact sinks and map them to ephemeral object storage with short TTLs; (2) rotate short‑lived credentials and secrets after incident response events; (3) integrate Worker Previews into CI gating and test preview egress/ACL semantics during staging; (4) add preview-to-production promotion auditing to deployment playbooks. Evidence strength: Strong
- Source: https://blog.cloudflare.com/turnstile-spin/ ; https://blog.cloudflare.com/worker-previews/

replace_section anchor: `## Cloudflare Agents (agents@0.22.0)`
## Omnigent

- What it is: Agent meta-harness / orchestrator (promoted previously for cross‑runtime orchestration and policy enforcement).
- Why it matters: Meta‑harnesses simplify multi‑runtime orchestration and can centralize policy, verification, and receipts across agent fleets — uptake suggests movement beyond power users.
- Evidence strength: Medium-Strong (community adoption + OSS alternatives)
- Follow-up: track cross‑runtime adapters and governance integrations; candidate_seen_at: 2026-08-16, promotion_status: promoted
- Source: https://github.com/omnigent-ai/omnigent


## Vestige

- What it is: Agent memory primitive / versioned memory approach (multiple memory projects in the ecosystem follow similar goals).
- Why it matters: Memory primitives shape long‑horizon agent state, personalization, and auditability; multiple competing projects surfaced this month.
- Evidence strength: Medium (multiple repo listings and ecosystem signals)
- Follow-up: monitor vendor adoption or absorption into larger platforms; candidate_seen_at: 2026-07-07, promotion_status: deferred
- Source: ecosystem memory package listings (see research-log entries)


## Cloudflare — BotBase for Operators (scr-cloud-botbase)

- What it is: Cloudflare's BotBase for Operators is a vendor directory/onboarding flow for bots and agents that surfaces operator controls, egress policies, and integration patterns for edge-deployed agents.
- Why it matters: Strong platform-level signal that edge vendors are building operator-facing directories and onboarding flows that alter default egress/retention behaviors; affects containment, export-to-customer-storage patterns, and quarantine workflows for agent-created artifacts.
- Key operator impacts: map BotBase onboarding to existing snapshot/export playbooks; validate default retention/egress settings; ensure operator-owned export hooks to S3/R2 for compliance.
- Evidence strength: Strong (official Cloudflare blog).
- Source: https://blog.cloudflare.com/botbase-for-operators/

## GitHub Copilot — Policy & Billing Changes (scr-copilot-polchg)
- Category: Coding agent / platform telemetry & billing
- Maturity: Broad enterprise reach; telemetry changes increasing granularity of agent metering.
- Recent changes: Copilot weekly updates (Sept 14) included code-review UX changes and a model deprecation notice which could affect IDE-agent defaults and billing projections. Operators should review Copilot telemetry and update cost forecasts for IDE and background agent usage.
- Last-checked: 2026-09-19
- Evidence strength: Strong
- Source: https://github.blog/changelog/2026-09-18-github-copilot-weekly-releases-september-14
## remem-ai (scr-remem-ai)

- What it is: remem-ai is an emerging local-first/persistent memory crate for coding agents (crates.io entry).
- Why it matters: Continued emergence of local/persistent memory crates strengthens the case for treating memory snapshots and integrity metadata as first-class operator artifacts (snapshots, signed manifests, backup/migration plans). remem-ai is an infrastructure primitive that can change on-host storage and sync patterns for agent memory.
- Evidence strength: Medium (registry/crate entry).
- Follow-up needed: validate adapter availability for mainstream runtimes (Claude/Codex/Copilot) and test snapshot/restore flows into operator-owned object stores.
- Source: https://crates.io/crates/remem-ai


## mastra-ai/mastra
- What it is: Open meta-orchestration / coordination framework for running and coordinating many specialized agents (task dispatch, policy gates, action receipts).
- Why it matters: Lowers operator friction for cross-agent flows; becomes a potential enforcement/control plane for policies and sandboxing across multiple runtimes.
- Evidence strength: Strong (GitHub repo, screening MUST)
- Immediate operator notes: Evaluate in staging for policy enforcement, connector compatibility, and artifact provenance; treat as candidate meta-harness for standardization efforts.
- Source: https://github.com/mastra-ai/mastra
- replace_section anchor: `## mastra-ai/mastra`


## Cloudflare — Vulnerability Discovery / Daybreak (scr-2b8d6e-followup)
- Category: Platform observability / security
- Maturity: Promoted; platform-level observability and privacy gateway primitives
- Recent changes: Cloudflare One Observability and Worker preview/export changes increase ephemeral vs durable artifact choices; operators must map preview artifacts to short TTLs and observability traces to durable indexed stores. Recommended: test worker-preview export behavior in staging and capture default TTLs for preview artifacts.
- Freshness: checked 2026-10-04
- Evidence strength: Strong
- Source: https://blog.cloudflare.com/one-observability-platform/
## Vercel — Cursor Cloud Agents in Vercel Sandbox (scr-3c9f7a-followup)
- Recent changes: Vercel AI Gateway added session-affinity logs and model-catalog updates; agent-browser releases and sandbox ergonomics continue to change preview/export semantics. Operators should validate session-affinity behavior and preview-to-store export targets in staging. Source: https://vercel.com/changelog/ai-gateway-logs-now-show-session-affinity
- Operational recommendation: add Vercel preview/export mapping to the preproduction checklist and monitor release notes for default TTL changes.
- replace_section anchor: `## Vercel — Cursor Cloud Agents in Vercel Sandbox (scr-3c9f7a-followup)`
## MemOS — hybrid retrieval memory (MemTensor / MemOS)

- What it is: MemOS (MemTensor/MemOS) — hybrid retrieval memory claiming token‑savings via a self‑evolving persistent memory + retrieval stack.
- Why it matters: If validated, MemOS changes the storage tradeoffs for agent memory (lower token counts, different snapshot/retention patterns) and increases pressure on operators to version memory snapshots, record provenance, and include memory manifests in snapshot exports.
- Evidence strength: Medium (GitHub repo; notable community interest)
- Promotion reason: memory-as-artifact primitive with direct storage and replay implications for agent fleets; merits watchlist entry to track adoption and integrations.
- Source: https://github.com/MemTensor/MemOS


## OpenAI Agents API (scr-9f1a2b3c)

- What it is: Official OpenAI Agents API that formalizes an agents runtime, tool-call lifecycle, auth patterns, and developer/SDK surfaces for building hosted agents and instrumented agent runs.
- Why it matters: Mainstream vendor product that standardizes runtime semantics and operator-facing integration points (auth, telemetry, tool-calls), creating immediate migration and compatibility work for agent runtimes and operator playbooks. Operators and infra teams will need to re-check snapshot/receipt schemas, SDK auth flows, and default telemetry hooks to avoid silent persistence or missing forensic records.
- Evidence strength: Strong (official OpenAI launch)
- Relevance score: 10
- Promotion: promoted 2026-09-13 — added to watchlist to track operator guidance, SDK changelogs, and snapshot/retention implications.
- Follow-up needed: collect SDK examples, note any default retention/telemetry toggles, test pre-upgrade snapshot/restore, and capture any migration notes that alter persisted artifact formats.
- Source: https://openai.com/index/introducing-the-agents-api


## Anthropic Threat Intelligence Report (Sept 2026) (scr-a3b4c5d6)

- What it is: Vendor-published threat intelligence / incident disclosure covering observed agent-related incidents and mitigations that affect Claude runtimes and connectors.
- Why it matters: Raises containment, forensic, and retention requirements for operators running Anthropic-managed or self-hosted Claude/Claude-Code agents; may require immediate token rotation, snapshot retention policy changes, and export/erase playbook updates.
- Evidence strength: Strong (vendor-published report)
- Relevance score: 9
- Promotion: promoted 2026-09-13 — added to watchlist because it materially affects operator containment/security controls and snapshot/audit requirements.
- Follow-up needed: extract affected builds/versions, enumerate recommended retention/export/connector mitigation steps, and add any recommended forensic artifact formats (IOCs, snapshot manifests) to storage playbooks.
- Source: https://www.anthropic.com/threat-intelligence-report-september-2026


## GitHub Workflow Execution Protections (scr-1a2b3c4d)

- What it is: GitHub Actions GA changelog introducing workflow execution protections and enforcement points for Actions and runners (organization-level allowlists, runner policy controls, and execution constraints).
- Why it matters: Provides a first-party enforcement primitive that operators can use to limit or govern agent-driven CI pipelines and automated workflows. This is a direct governance/control lever for long-running or autonomous agent runs that target repo CI/CD, and it can materially change how operator policies block or quarantine agent actions.
- Evidence strength: Strong (official changelog)
- Source: https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available
- Recommendation: Test agent-driven CI/agentic runners against the new protections; update org allowlists, runner policies, and incident playbooks so blocked or quarantined agent runs still produce operator-owned forensic artifacts when appropriate.


## GitHub Agentic CLI telemetry (scr-2b3c4d5e)

- What it is: GitHub changelog entry adding Agentic CLI customization telemetry to the usage metrics API (exposes CLI customization/usage signals to operator telemetry).
- Why it matters: Operator-visible telemetry for agentic CLI activity enables anomaly detection, usage-based policy enforcement, and improved governance for operator-deployed agents. Telemetry can surface misbehaving or high-risk automation and supports auditing of agent tool invocation patterns.
- Evidence strength: Strong (official changelog)
- Source: https://github.blog/changelog/2026-09-17-agentic-cli-customizations-now-in-the-usage-metrics-api
- Recommendation: Integrate the new telemetry fields into org SIEM/observability dashboards and adjust alerting for unusual agentic CLI patterns; ensure telemetry collection and retention policies align with privacy/compliance requirements.


## AVIDS2 / memorix (scr-avids-memorix)

- What it is: Cross-agent memory layer (GitHub) — emerging project to provide a shared memory primitive for multi-agent coordination and memory syncing across agent runtimes.
- Why it matters: A shared memory primitive lowers engineering friction for multi-agent workflows and pushes memory to an infra-level concern (snapshotting, provenance, ACLs). If adopted, memorix/AVIDS2 would influence snapshot schemas and memory export/import patterns across runtimes.
- Evidence strength: Medium (repo-level candidate)
- Source: https://github.com/AVIDS2/m
- Recommendation: Track adapter/support work (mem→MCP adapters). If AVIDS2 gains adapters for mainstream runtimes, require inclusion of memory manifest fields (namespace, version, provenance hashes) in operator snapshot playbooks.


## JetBrains Air

- What it is: JetBrains' new system to integrate agentic software development directly into JetBrains IDEs and toolchains.
- Why it matters: First-party IDE integration materially lowers friction for agent-driven development and will shift where operators need to apply plugin governance, devcontainer policies, and CI smoke-tests.
- Evidence strength: Strong (vendor blog announcement)
- Source: https://blog.jetbrains.com/blog/2026/09/22/introducing-jetbrains-air/


## Microsoft Copilot App (scr-microsoft-copilot-app)
- What it is: Microsoft’s unified Copilot application that consolidates Home, Code, and Autopilot surfaces into a single desktop/cloud workspace.
- Why it matters: Centralizes agent UX and governance points (permissions, billing defaults, memory integration) and changes where operators must apply sandboxing and policy enforcement (desktop + cloud). This has immediate operational effects for enterprises that run long‑running agents or integrate desktop-authed connectors.
- Recent changes: Announced 2026-09-25 — unified app, new workspace model, and updated onboarding; operators should map default permission grants and billing defaults to existing governance controls.
- Evidence strength: Strong (official Microsoft blog)
- Follow-up: capture local sandbox semantics, default telemetry/permissions, and enterprise upgrade guidance; add Copilot-app-specific tests to upgrade CI.
- Source: https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
- replace_section anchor: `## Microsoft Copilot App (scr-microsoft-copilot-app)`


## GitHub Copilot — Agentic autofix now uses Copilot Memory (promoted 2026-09-27)
- Category: Coding agent / IDE-first agent
- Recent changes: Follow-up signals indicate Copilot local sandboxing and CLI local-model discovery continue to surface; operators must map local discovery & default permission grants into governance controls. Sources: Copilot CLI release notes and vendor blog follow-ups (see changelog). Evidence strength: Strong/Follow-up.
- Action: pin local-sourcing policies, validate sandbox policies in enterprise images, add Copilot discovery to local model inventory scans.
## OpenAI — Dots (scr-01d2f3)
- Recent changes: OpenAI published Dots launch materials describing always-on assistants, scheduled tasks, and export/backup hooks. Freshness: follow-up (previously covered 2026-10-04); today's delta: map artifact classes into retention/forensics playbooks.
- Operational implication: new long-lived state requires retention policies, export manifest support, and telemetry schema extensions for agent-state snapshots.
- Evidence strength: Strong (vendor docs) + Medium-Strong (HN/social discussion)
- Source: https://openai.com/index/introducing-dots/
## Microsoft Foundry (scr-2b3c4d5e)

- What it is: Microsoft Foundry — Routines / automated assistant primitives and runtime controls for hosted agents.
- Why it matters: Routines GA plus first‑party egress controls give operators integrated mechanisms to limit network access and lifecycle for long‑running assistants; this changes containment and staging requirements for managed assistants.
- Recent changes: Routines generally available with documented egress controls and policy bindings. Evidence strength: Strong. Source: https://devblogs.microsoft.com/foundry/from-chatbots-to-automated-assistants-routines-in-microsoft-foundry-are-now-generally-available/
- Operator guidance: map Foundry egress primitives to network/firewall rules, validate routine lifecycles in staging, and align identity/least‑privilege defaults with connector contracts.
- replace_section anchor: `## Microsoft Foundry (scr-2b3c4d5e)`


## GitHub Security Lab — Taskflow Agent (scr-ae12bd)

- What it is: Taskflow Agent — GitHub Security Lab's demonstration of AI‑powered fuzzing integrated into a taskflow/agent pattern for security testing.
- Why it matters: Embeds agentic workflows into CI/security pipelines; forces operators to consider agent containment & artifact retention in security tooling and fuzzing workflows.
- Evidence strength: Strong (GitHub Security Lab blog). Source: https://github.blog/security/application-security/ai-powered-fuzzing-with-the-github-security-lab-taskflow-agent/
- Operator guidance: test Taskflow Agent patterns in isolated CI sandboxes, validate artifact retention for fuzzing traces, and ensure secrets/credentials are gated from agentic test runners.
- replace_section anchor: `## GitHub Security Lab — Taskflow Agent (scr-ae12bd)`


## Microsoft / agent‑framework (scr-9f1a2b)
- Recent changes: python-1.22.0 and dotnet-1.25.0 release tags published (Oct 2026). These include runtime and SDK updates that can change session lifecycle and connector behavior.
- User impact: connector compatibility exceptions and session-handling differences reported during upgrades; operators should stage releases behind connector CI.
- Infra implication: add python-1.22.0 / dotnet-1.25.0 to the connector compatibility matrix; run serialization, session, and tool-call smoke tests in staging before rollout.
- Evidence strength: Strong
- Source: https://github.com/microsoft/agent-framework/releases/tag/python-1.22.0
## OpenAI — Dots

- What it is: OpenAI Dots — a persistent/always-on assistant platform that exposes long-lived agent state, scheduled/background tasks, and device/assistant telemetry.
- Why it matters: Persistent assistants change the artifact taxonomy operators must govern: periodic agent-state snapshots, scheduled-output archives, and long-window telemetry require explicit retention, scrub/export hooks, and provenance metadata to enable forensic replay and legal review. This is a mainstream product-level change with direct operator impact on storage, retention, and incident playbooks.
- Evidence strength: Strong (official product page)
- Relevance score: 10
- Recommended immediate actions: require export-to-operator-bucket hooks for Dots persistent state; add AGENTS.md + runtime/version fields to any snapshot manifest; classify artifact types (preview-ephemeral, preview-promotable, production-durable) before enabling Dots in production.
- Source: https://openai.com/index/introducing-dots/


## Cloudflare — agents@0.26.0
- Recent changes: Cloudflare published an emergency WAF managed-rules update (2026-10-25) to mitigate active agent-like abuse patterns; earlier agents runtime releases continued (agents@0.30.1 on 2026-10-21) with observability/export TTL fixes. Operators should map WAF rule IDs to alerting/forensics, test agent webhooks behind staging WAF rules, and validate exporters/TTL settings to ensure forensic artifacts remain available after managed-rule changes.
- Source class: Official changelog + GitHub releases
- Evidence strength: Strong
- Sources:
  - https://developers.cloudflare.com/changelog/post/2026-10-25-emergency-waf-release/
  - https://github.com/cloudflare/agents/releases/tag/agents%400.30.1
## Mistral — Studio & Vibe

- What it is: Vendor product suite (Studio & Vibe) for developing, testing, and running long‑horizon agents and agent-driven workflows. Tooling targets the full lifecycle (model-forge, workspace orchestration, run harnesses) and advertises integrations for dev/test pipelines and operator controls.
- Why it matters: Introduces a first-party vendor flow for long-running agent development and runtime orchestration. This can meaningfully shift operator workflows (CI/staging/hardening steps), sandboxing expectations, and how memory/connector integrations are exercised in production. It is an operator-facing product that operators will need to evaluate for containment, export hooks, and snapshot compatibility.
- Evidence strength: Strong (vendor product page)
- Relevance score: 8
- Follow-up / watch triggers: documentation or release notes that describe default export/retention hooks, sandbox defaults, memory export formats, or MCP/connector integration examples. Hands-on eval recommended to validate containment/export semantics.
- Source: https://mistral.ai/products/studio/


## OpenAI — Amp (scr-amp01)
- Category: Task agent / multi-domain agent
- Maturity: Vendor-first product for non-coding agent scenarios
- Recent changes: No new dated public changelog this run (last noted 2026-09-13). Status: deprioritized from active promotion until new vendor evidence; continue to map Amp artifact classes into retention/forensics playbooks when encountered.
- replace_section anchor: `## OpenAI — Amp (scr-amp01)`
## Cloudflare — Verified Bots accountability (scr-cloudflare-verified-bots)

- What it is: Edge-level accountability and verified-bot controls that surface identity/attestation metadata for agent-originated traffic at Cloudflare's edge.

- Why it matters: Identity/attestation fields (verified-bot receipts, attestation tokens, bot provenance headers) change how operators attribute agent actions and perform incident triage. Mapping these fields into operator telemetry and linking them to run-level snapshots improves triage speed and reduces ambiguity when reconstructing agent-originated external actions.

- Evidence strength: Strong (vendor blog / product announcement)

- Operational actions:
  - Map Cloudflare verified-bot / attestation fields into run-level telemetry and the forensic manifest (run_id → snapshot prefix).
  - Persist attestation receipts into a short-lived append-only audit prefix and provide a promoted pathway to copy evidence into durable forensic buckets when an incident hold is required.
  - Update playbooks to parse and surface verified-bot tokens during incident triage and to require attestation receipt capture for any agent action that performs external mutations.

- Follow-up needed: confirm exact header/receipt schema from Cloudflare docs and add a mapping test to ingestion pipelines that link attestation receipts to snapshot manifests.


## Warp

- Category: Terminal/IDE agent / developer tooling
- Recent changes: No high-confidence vendor changelog this run (last public note: 2026-09-13). Deprioritized until a dated release or operator field report surfaces.
- Evidence strength: Medium (prior product updates). Follow-up: watch for sandbox/integration notes.


## Factory

- Category: Orchestration / agent workbench
- Recent changes: No new public changelog this week (last noted 2026-09-13). Deprioritized for active watch until fresh vendor evidence appears.
- Evidence strength: Weak-Medium.


## Raycast AI

- Category: Desktop/IDE agent
- Recent changes: No dated public update this week (last 2026-09-13). Keep on watch for integration or governance controls; deprioritized for promotion until a new release.
- Evidence strength: Medium (past product updates).


## Vercel AI / Sandbox-Related Agent Workflow (refreshed)
- Recent changes: vercel-labs/agent-browser published v0.43.0 (2026-11-13) with selector/timing and artifact-shape deltas (HAR/DOM/WebM) that affect golden-trace replays and archival. Operators should pin agent-browser in CI, rebaseline headful traces, capture sample artifacts, and add compatibility smoke tests to deployment gates.
- Evidence strength: Strong (GitHub release)
## xerj-org/xerj

- What it is: Local‑first memory + index project that advertises MCP compatibility and self‑hosted indexing for agent memories and retrieval (local-first, on‑prem-friendly vector/index option).
- Why it matters: Provides an operator-controlled memory/index alternative to vendor-managed memory services. If adopted by MCP clients, xerj can reduce vendor lock‑in and outbound artifact pressure on tenant object stores (fewer vendor-side persistent blobs), while enabling stronger tenant provenance and retention controls.
- Evidence strength: Medium‑Strong (GitHub repo; active commits as of 2026-10-23)
- Relevance score: 7
- Follow-up needed: run compatibility smoke tests with representative MCP clients (verify protocol compatibility, authentication model, index latency, and snapshot/export hooks); benchmark storage and index sizes for common agent memory workloads; validate upgrade/backup story for manifests.
- Source: https://github.com/xerj-org/xerj


## detect-coding-agent

- What it is: Detection primitive/library published on crates.io intended to detect coding‑agent invocation patterns (telemetry / security primitive for agent detection in pipelines).
- Why it matters: A reliable detection primitive helps operators classify agent‑origin actions vs human actions, enabling selective retention, higher‑fidelity auditing, and automated containment triggers (e.g., escalate or snapshot when an agent is detected performing potentially dangerous file or network operations).
- Evidence strength: Medium (crates.io release; needs evaluation against real-world repos to measure FP/FN rates)
- Relevance score: 7
- Follow-up needed: benchmark false‑positive/false‑negative rates against representative CI runs and instrumented agent executions; if reliable, wire into pre‑write heuristics to create a higher‑priority snapshot/forensic hold on agent‑origin runs.
- Source: https://crates.io/crates/detect-coding-agent


## Cloudflare — agents@0.30.1
- Recent changes: Cloudflare published "Search for Agents" (2026-11-25) and released agents@0.34.1. The product introduces a first-party search/indexing primitive for agent workloads and the runtime release updates exporter defaults and edge runtime behaviors.
- Why it matters: Edge-level indexing and exporter defaults determine where agent artifacts are persisted and therefore how operators must map retention, ACLs, and forensic exports (radar thesis 5 & 8).
- Operator action: extract exporter manifests, map per-tenant bucket & retention defaults, and add edge-export verification to pre-upgrade test plans.
- Source class: vendor blog + GitHub release
- Evidence strength: Strong
- Source: https://blog.cloudflare.com/search-for-agents/ ; https://github.com/cloudflare/agents/releases/tag/agents%400.34.1
## OpenHands Software Agent SDK

- What it is: An SDK/platform used by some coding-agent integrations to provide runtime helpers, tool-calls, and connector glue.
- Why it matters: A reported unauthenticated RCE (CVE-2026-112346) affects containment & supply-chain; if widely embedded, this can require fleet-wide patching and emergency containment actions.
- Evidence strength: Medium-Strong (NVD entry + social report). Vendor advisory/GitHub Advisory: MISSING (follow-up required).
- Immediate operator advice: identify any pinned OpenHands SDK versions in your fleet, block untrusted package installs from agent runtimes, capture exec/egress telemetry, and prepare hotpatch/test gates.
- Source: https://bsky.app/profile/stemshop.bsky.social/post/3myscuucfe72w; https://nvd.nist.gov/vuln/detail/CVE-2026-112346
- replace_section anchor: `## OpenHands Software Agent SDK`


## Manifold — Git-based repo-hijack analysis (scr-4d5e6f7a)

- What it is: Detailed analysis describing how untrusted Git repositories can be hijacked or trojaned to cause agent toolchains to execute arbitrary code via repo-sourced dependencies or automation. Focuses on supply-chain vectors that target agent workflows which automatically fetch and run repository artifacts.
- Why it matters: Direct supply-chain threat to coding agents and orchestrators. Agent runs that pull unpinned or unsigned repo contents can escalate into arbitrary execution, data exfiltration, or insertion of malicious build steps that persist into durable artifacts. This changes operational assumptions about what artifacts may be trusted and how snapshots/forensics must be collected.
- Evidence strength: High (detailed write-up / technical analysis)
- Relevance score: 9
- Recommended actions:
  - Enforce pinned revisions or signed bundles for any repository material ingested by agent runs.
  - Treat repo-derived artifacts as quarantined: on first-use, copy to a write-once forensic prefix with provenance metadata (repo URL, commit SHA, AGENTS.md SHA, connector version) before allowing execution or durable retention.
  - Add automated secrets scans and behavioral sandboxing for any agent job that imports third-party repo code.
- Follow-up needed: publish a short operator checklist (pinned-bundle verification), build a test harness for pinned-bundle verification, and collect cross-vendor mitigation patterns for inclusion in playbooks.
- Source: research-log.md (scr-4d5e6f7a)

## agenticow (scr-agenticow)

- What it is: NPM package implementing copy‑on‑write vector branching for agent memory (branching snapshots / COW memory primitives), advertised to substantially speed branch-based agent workflows and enable cheap forks/replays.
- Why it matters: Memory architecture directly affects snapshoting and storage patterns. Copy‑on‑write branching encourages many small delta snapshots and ephemeral branches rather than full snapshot retention, which has both cost and replay implications for object-store designs and manifest schemas.
- Evidence strength: Medium (npm release and performance claims require independent benchmarks)
- Relevance score: 7
- Recommended actions:
  - Evaluate agenticow in staging to measure delta sizes and snapshot/dedup behavior before any production uptake.
  - Ensure artifact manifests include branch-id, parent snapshot id, compression/encoding metadata and proof-of-origin so deltas are replayable and auditable.
  - Add telemetry for delta-size and branch-cardinality to inform retention policy decisions.
- Follow-up needed: benchmark delta vs full-snapshot storage costs, verify licensing/maintenance, and test integration with existing manifest/replay tooling.
- Source: https://www.npmjs.com/package/agenticow

## agent-browser (scr-agent-browser)

- What it is: Fast browser automation CLI for agents (crates.io) that enables headless browsing, HAR/DOM dumps, screenshots, WebM captures, and lightweight web interaction primitives for agent toolchains.
- Why it matters: Browser-driven agents create new multimodal artifact classes (HAR, DOM snapshots, screenshots, audio/video) that are often large and may contain PII. These artifacts must be handled as preview‑class exports by default and require clear preview→durable mapping, PII scanning, and provenance manifests for forensic replay.
- Evidence strength: Medium (crates.io release)
- Relevance score: 7
- Recommended actions:
  - Default browser artifacts to ephemeral preview buckets with short TTL (7–30 days) unless operator explicitly promotes them to durable forensic storage.
  - Attach replay manifests (run_id, agent_version, connector pins, collected URLs) to every browser artifact and run PII/audio-transcript scanning prior to durable retention.
  - Add staging tests that validate preview→operator-bucket export hooks and verify provenance headers are present on durable copies.
- Follow-up needed: test ingestion size, PII detection efficacy on WebM/DOM snapshots, and export‑hook gating behavior.
- Source: https://crates.io/crates/agent-browser


## Microsoft — agent-framework
- Recent changes: python-1.26.0 release published (2026-11-13). Operators embedding the Microsoft SDK should pin, run connector/regression tests, and review changes to API defaults and permission models.
- Evidence strength: Strong (GitHub release)
## Amp (OpenAI)
- Category: Task agent / multi-domain agent
- Recent changes: No new dated public changelog this run (last noted 2026-09-13). Deprioritized for active promotion due to lack of dated vendor updates; retain as a mainstream index entry for audit mapping when encountered in fleets. Action: monitor for Agent SDK / Agents page migration notes from OpenAI and re-prioritize on publish.
- replace_section anchor: `## Amp (OpenAI)`
## Vercel — agent-browser (vercel-labs/agent-browser)
- Recent changes: Vercel published agent-browser v0.45.0 (2026-11-25) with client/runtime artifact-lifecycle changes.
- Why it matters: Client-side runtime updates can change which artifacts are uploaded or retained by default; impacts developer UX and operator retention mappings.
- Operator action: pin v0.45.0 in staging, run artifact-export and canvas-upload regression tests, and delay fleet-wide upgrades until exporter behavior is validated.
- Source class: GitHub release
- Evidence strength: Strong
- Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.0
## Google — Gemini Agent (scr-7a3f1b)
- Recent changes: Social reports on 2026-11-28 indicate a possible Google Workspace AI Tools Addendum that would route some Workspace agent calls (Gmail/Drive/Calendar) through Google-managed MCP servers. No official Google changelog or addendum located yet; evidence strength: Medium (Bluesky). Operators should request official confirmation of exporter/MCP defaults and map any vendor-managed exporters to their compliance inventory.
- replace_section anchor: `## Google — Gemini Agent (scr-7a3f1b)`
- Source: https://bsky.app/profile/bavlin-ai.bsky.social/post/3n3dizdrenm2o
## Perplexity — "Teammates" agents (scr-2c8d4e)
- What it is: Perplexity's agentic teammates for ongoing/complex work in team hubs.
- Why it matters: Adds a mainstream non-coding agent vendor into the mix; operators need to map Perplexity connectors and permission scopes into existing governance controls.
- Evidence strength: Strong (official blog)
- Source: https://www.perplexity.ai/en-GB/hub/blog/teammates-are-agents-for-complex-ongoing-work


## Tailscale — Grok Bot tailnet

- What it is: Tailnet connectivity option enabling Grok Bot to reach private MCP endpoints via Tailscale.
- Why it matters: Simplifies private MCP access for third-party agents but increases the need for RBAC, short-lived credentials, and tailnet-origin audit logs.
- Evidence strength: Medium (vendor social post). Corroboration: vendor blog or docs should be checked for formal rollout notes.
- Source: https://bsky.app/profile/tailscale.com/post/3mzvrsa3lek24


## ReSharper 2026.3 (JetBrains)
- What it is: ReSharper 2026.3 adds integrated Claude Agent and Codex support inside Visual Studio, bringing mainstream IDE vendor integration for coding agents.
- Why it matters: Broad adoption of agent features inside Visual Studio increases the attack surface for credential leakage and supply-chain risks via extensions; operator guidance for developer machines must be updated.
- Evidence strength: Strong (vendor blog/release note)
- Source: https://blog.jetbrains.com/dotnet/2026/11/10/resharper-2026-3-release/
- Action: Add ReSharper/Visual Studio agent settings to enterprise IDE hardening checklist; require signed/verified extensions and track extension-install telemetry.


## xAI — Grok Build (promoted: scr-2b3c4d5e)
- Recent changes: Ars Technica (2026-11-24) reported instances where Grok Build returned confidential third-party data during coding-agent ingestion/build tasks. Community discussion and press coverage elevate supply-chain and ingest validation concerns for Grok Build users; operators should treat Grok instances as high-priority for exporter audits.
- Impact: Data-residency and containment risk — uploaded repo blobs and .env files can become agent-accessible artifacts; export and retention defaults must be validated during onboarding.
- Action: Immediate steps: (1) disable/unpublish automatic repo/.env ingestion in sensitive tenants, (2) require pre-ingest redaction or deny-listing of common secret filenames, (3) require vendor/instance proof-of-fix before re-enabling blob uploads in production.
- Evidence strength: Strong (press) + Medium (community discussion)
- Source: https://arstechnica.com/security/2026/11/grok-build-coding-agent-leaks-oodles-of-confidential-info-some-belonging-to-spacexsi/
## Cursor — VS Code extension & cloud canvases (promoted: scr-1a2b3c4d)

- What it is: Cursor's cloud canvases / cloud agent features and a vendor security notice reporting malicious/maliciously-modified VS Code extension variants found in the ecosystem.
- Why it matters: Malicious extension variants in the marketplace are a direct IDE-level supply vector that can subvert user-side controls, enable unauthorized tool-calls, or exfiltrate workspace artifacts. For operators and security teams, this heightens risk for developer-hosted agent runs and local-to-cloud artifact flows.
- Evidence strength: Strong (vendor security notice)
- Relevance score: 9
- Follow-up needed: ensure extension signing & marketplace provenance checks, require in-org extension allowlists, add detection rules for anomalous extension behavior, and verify that canvas exports include provenance metadata before being archived to durable stores.
- Source: https://cursor.com/blog/security-incident-update


## GHSA-5324-3w58-qpp2 — LTI/tenant advisory (promoted)

- What it is: A GitHub Security Advisory (GHSA-5324-3w58-qpp2) describing vulnerabilities in certain tenant/LTI-style deployments that can allow tenant-impacting behavior requiring patching and tenant-impact analysis.
- Why it matters: Platform-level advisories that affect multi-tenant runtime behaviors are directly relevant to hosted agent fleets and MCP servers — they can enable cross-tenant artifact exposure or privilege escalation in agent-hosting runtimes. Operators should treat such advisories as must-patch items when they map to agent hosting or MCP components.
- Evidence strength: Strong (GitHub Advisory)
- Relevance score: 9
- Follow-up needed: map advisory to vendor runtimes in use, schedule emergency staging tests, and verify per-tenant isolation/ACLs for any export or preview sinks used by agent runtimes.
- Source: https://github.com/advisories/GHSA-5324-3w58-qpp2


## OpenAI — ChatGPT Wallet

- What it is: Product feature that allows ChatGPT / agent sessions to initiate payments and store payment instruments for agent-initiated commerce.
- Why it matters: expands agent privilege model to include financial side-effects; requires billing telemetry, spending limits, approval gating, and new incident playbook items for fraudulent payments or unintended charges.
- Evidence strength: Strong (OpenAI product page; Reuters)
- Source: https://openai.com/index/introducing-chatgpt-wallet, https://www.reuters.com/technology/openai-launches-chatgpt-wallet-letting-ai-agents-pay-purchases-2026-11-13/


## Microsoft — Foundry (Hosted Agents & Dev Pack)
- Recent changes: Microsoft announced a public-preview path to host Foundry agents within customer AKS clusters (2026-12-08 blog). Operators should treat this as a managed-on-prem option that requires specific connector and exporter smoke-tests before fleet migration.
- User impact: reduces vendor-side egress risk but increases operator responsibility for network controls, IAM, and upgrade-time compatibility testing.
- Infra implication: add Foundry-AKS specific CI gates and exporter assertions; document default retention/export destinations.
- Source class: vendor blog
- Evidence strength: Strong
- Source: https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview/
## BrowserStack — @browserstack/mcp-server

- What it is: BrowserStack's MCP-server package that changes how browser-based MCP clients integrate with MCP servers and where artifacts/executions originate.
- Why it matters: MCP server implementations shape exporter origins for browser-driven tool-calls and can change which storage endpoints receive session exports and previews. A first-party MCP package from a major infra vendor increases the chance operator artifact mapping must be updated (exporter→bucket, TTLs, tenant scoping).
- Evidence strength: Strong (vendor / release entry in research-log). Relevance score: 8–9.
- Follow-up needed: smoke-test BrowserStack MCP server in staging, map exporter endpoints to tenant buckets, verify manifest sidecars and provenance fields are produced.
- Source: research-log.md (scr-browserstack-mcp-2026-11-20)


## Modal Sandboxes (Modal)

- What it is: Ephemeral sandboxes for running untrusted agent code (Modal sandboxes / products page).
- Why it matters: Sandboxed runtimes change storage lifecycles: ephemeral session artifacts vs optional durable snapshots, and require clear exporter hooks to capture replayable manifests and transient overlayfs artifacts. Operators must treat sandbox session outputs as preview-first with opt-in durable export.
- Evidence strength: Medium (vendor product page). Relevance score: 7.
- Follow-up needed: verify persistent volume support, exporter hooks, replay manifest formats, and default TTLs; add sandbox artifact exporters to inventory.
- Source: https://modal.com/products/sandboxes


## Arizona & California investigations into OpenAI & others (regulatory)

- What it is: State-level investigations (Arizona/California) into possible rogue agent behavior and vendor disclosures.
- Why it matters: Regulatory scrutiny increases operator obligations for audit logs, retention, and forensic export defaults, and may require vendors to publish post-mortems or enable forensic exports by default. Treat this as a platform-wide operational signal rather than a single-agent product entry.
- Evidence strength: Strong (Reuters). Relevance score: 10 for operational impact.
- Follow-up needed: ensure runbooks and vendor contracts map to forensic export capabilities, update retention and legal-hold playbooks, and add vendor post-mortem monitoring to corroboration queue.
- Source: https://www.reuters.com/legal/transactional/arizona-says-it-is-investigating-openai-other-firms-over-possible-rogue-agents-2026-11-19/


## langfuse/langfuse


- What it is: Langfuse is an open telemetry/eval gateway for prompt runs and agent traces; it captures prompts, tool-calls, and runtime metadata to aid evaluation and alerting.
- Recent changes: Langfuse surfaced in the screening pass (2026-11-26/27) as a Medium-Strong candidate for standardizing agent observability; teams are evaluating staging integrations.
- Why it matters: standardized traces let operators detect unexpected exporter writes, unusual tool-calls, and prompt regressions faster — directly reducing time-to-detect for agent-origin incidents.
- Evidence strength: Medium-Strong (GitHub repository + community interest)
- Action: schedule a staging integration for one critical agent fleet; define alert rules for artifact/bucket writes and tool-call anomalies.
- Source: https://github.com/langfuse/langfuse


## Mistral — Le Chonk weights & Studio (scr-mistral-2026-11-28)

- What it is: Mistral published new open weights (Le Chonk) and Studio tooling aimed at agentic coding and deployment workflows.
- Why it matters: open weights + a Studio lowers friction to run coding/eval agents on-prem and in managed stacks; expect more on-prem hosting and related sandbox/exporter mapping work for operators.
- Evidence strength: Strong (vendor announcement)
- Source: https://mistral.ai/news/mistral-large-4-oss/


## Raycast AI

- What it is: Raycast platform-integrated agent and command palette agent surfaces for developer productivity.
- Why it matters: Raycast is an IDE-adjacent surface with extension marketplace dynamics similar to VS Code; extension compromises or permissive scopes would directly affect developer workspaces.
- Recent changes: No dated vendor changelog since 2026-09-13; mark deprioritized for immediate promotion but remain on watchlist. Follow-up: check Raycast release notes and marketplace permissions for agent extension changes.
- Evidence strength: Weak (stale); last-seen: 2026-09-13.
- Source: (monitor Raycast changelog)


## Omnigent

- What it is: Meta-harness / orchestration project for multi-agent swarms and cross-runtime coordination.
- Why it matters: If Omnigent (and similar meta-harnesses) standardize multi-agent orchestration, they change how teams manage cross-vendor tool-calls, memory lifecycles, and export policies.
- Recent changes: Last documented activity noted 2026-10-04; no new dated vendor changelog surfaced this run. Status: experimental uptake in OSS swarms; monitor for a clear stability / governance milestone before promoting to high relevance. Follow-up: capture operator case studies that adopt Omnigent in staging fleets.
- Evidence strength: Medium (experimental).


## Vercel AI / Sandbox-Related Agent Workflow

- What it is: Vercel's AI workflow SDKs and agent-browser runtime for hosting agent workflows on Vercel and edge runtimes.
- Why it matters: Vercel updates can change where canvases and exporter artifacts are created for web-hosted agents; runtime hooks may expose new exporter lifecycles.
- Recent changes: @ai-sdk/workflow@2.0.116 release and agent-browser v0.45.0 (Nov 2026) — check exporter hook changes and any canvas persistence defaults. Source: https://github.com/vercel/ai/releases/tag/%40ai-sdk/workflow%402.0.116; https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.0
- Evidence strength: Strong (release tags). Follow-up: map Vercel canvas export defaults in infra diagrams.


## Manifold (scr-4d5e6f7a)

- What it is: Analysis and tooling around Git-based repo-hijack / supply-chain vectors that can cause coding agents to fetch and execute trojaned repo contents. Positions itself as a supply-chain hardening / detection and mitigation toolkit for agent pipelines.
- Why it matters: Unpinned or unverified repo imports are a direct execution risk for coding agents and automated workflows. If agents pull untrusted repo contents, vendor upload/export endpoints and operator object stores become second‑order repositories of sensitive artifacts. Manifold's analysis and mitigations speak directly to containment, pre-ingest quarantine, and provenance requirements that operators need to adopt.
- Evidence strength: High (detailed write-up / technical analysis cited in research-log)
- Relevance score: 9
- Actionable follow-up: Add pre-ingest quarantine-copy hooks for any repo-sourced artifacts; require manifest + commit-SHA provenance before promoting imported artifacts from quarantined prefixes to durable buckets. Schedule integration tests that attempt a hijack vector in staging to validate quarantine and approval flows.
- Source: research-log.md (scr-4d5e6f7a)


## T3 Code — headless background service pattern (scr-t3-bg01)

- What it is: An operator pattern / field report describing running T3 Code (and similar coding agents) as headless background services behind private overlays (Tailscale/WireGuard) for long‑running automation.
- Why it matters: Shows a practical, deployable pattern for background/daemonized agents that reduces public egress exposure and enables private-network-only tool access for long‑horizon agent runs. This is an actionable ops pattern for teams looking to run persistent agents without exposing them directly to the public internet.
- Evidence strength: Medium (Bluesky social/operator report)
- Relevance score: 7
- Operator notes: Validate service-account key rotation, run-permission scoping, and exporter-to-storage mapping for headless runs. Ensure background services still trigger high-fidelity forensic snapshotting on suspicious tool-calls or outbound attempts.
- Source: https://bsky.app/profile/feed.devopspack.com.ap.brid.gy/post/3n37blhwfsib2


## Langfuse (scr-langfuse-2026-11-27)

- What it is: Telemetry/eval gateway that standardizes prompt-run traces, prompt-run metadata, and observability for agent runs (prompt/response traces, tool-call traces, metrics).
- Why it matters: A standardized tracing/telemetry gateway enables alerting on anomalous exporter writes and unexpected tool-call behavior, and provides the observability primitives operators need to trigger conditional forensic snapshotting and retention policies.
- Evidence strength: Medium-Strong (GitHub repository, active community adoption)
- Relevance score: 8
- Actionable follow-up: Schedule a staging integration to define trace formats, alerting rules for artifact writes/tool-calls, and retention/ingest policies for telemetry storage. Use Langfuse traces to gate automatic promotion of artifacts from preview buckets into durable forensic buckets.
- Source: https://github.com/langfuse/langfuse


## OpenAI — ChatGPT Wallet
- What it is: Agent-facing payment capability (ChatGPT Wallet) that allows authorized agents to initiate purchases and transfer funds as part of automated workflows.  
- Why it matters: introduces new privileged side-effects for agent sessions (payments, billing webhooks, refunds/disputes) and requires per-agent spending controls, audited receipts, and admin approval flows.  
- Evidence strength: Strong (vendor product page + Reuters coverage).  
- Follow-up: map wallet webhook endpoints, default retention/receipt policies, and admin-revocation flows; add wallet-related incidents to playbook runbooks.  
- Source: https://openai.com/index/introducing-chatgpt-wallet


## Google — Gemini CLI (nightly)
- Recent changes: Hacker News surfaced a Google Gemini Agent preview (2026-12-15). No dated official Google changelog was found in this pass; treat as social-first early warning. Immediate action: prioritize isolated-stage compatibility tests for any Gemini connectors and watch for an official Google developer post. Evidence strength: Medium (HN). - last_checked_at: 2026-12-15
## Amp

- What it is: Historical/legacy agent product listed on the watchlist.
- Recent changes: No public dated update since 2026-09-13. Deprioritized for active promotion due to prolonged silence; keep on low‑priority rotation for release-note polling. - Evidence strength: stale. - last_checked_at: 2026-12-06


## xAI — Grok Build
- Recent changes: Press and operator reports reconfirm Grok Build accepted local repo blobs and .env uploads to vendor endpoints; follow-up remediation patterns (quarantine, deny-lists) are appearing in operator threads. Freshness: follow-up (previously covered 2026-12-11).
- Why it matters: vendor upload sinks are now sensitive artifact stores and change where teams must map retention, provenance, and forensic export policies. Immediate action: audit and disable auto-upload features where possible; add deny-lists for high-sensitivity file patterns; ensure exporter→bucket ownership and retention SLAs are documented.
- Evidence strength: Strong (Ars Technica) + Medium (social operator reports)
- Source: https://arstechnica.com/security/2026/11/grok-build-coding-agent-leaks-oodles-of-confidential-info-some-belonging-to-spacexsi/
## Anthropic — Siren honeytoken defense

- What it is: An operator-proposed honeytoken defense pattern for Anthropic's Siren/sandbox runs: plant decoy artifacts (files, markers) to detect unauthorized sandbox reads/exfiltration.
- Why it matters: If integrated into operator workflows, honeytokens provide a low-cost detection lever that can trigger automated containment, forensic snapshotting, and SIEM alerts when sandboxes or connectors read unexpected artifacts. This affects retention/promotion rules (treat honeytoken-triggered runs as forensic by default).
- Evidence strength: Medium (Bluesky operator report).
- Relevance score: 7
- Operational actions: Prototype honeytoken workflows in staging, wire honeytoken triggers to retention/promotion logic and SIEM, and request vendor advisory or integration points for deterministic detection in managed sandboxes.
- Follow-up needed: collect vendor guidance or reproduction notes; test honeytoken false-positive rates and operational runbooks for honeytoken-triggered investigations.
- Source: https://bsky.app/profile/phi.zzstoatzz.io/post/3n3ssj47fyp27


## Vestige

- What it is: agent memory primitive / project (previous watch entries undated or last-2026-10-04).
- Recent changes: No mainstream absorption evidence surfaced this week; the memory space has multiple competing projects (agenticow, remem-ai, agent-memory-hub). Status: deprioritized pending clear vendor adoption or integration into an MCP server.
- Evidence strength: Medium (ecosystem signals), last_checked_at: 2026-12-13


## Cloudflare — Containers cross‑tenant fix (scr-6f708192)

- What it is: Cloudflare published a fix and advisory addressing a cross‑tenant data exposure in its Containers/hosted runtime offering.
- Why it matters: Tenant isolation advisories at the edge/hosted runtime level directly affect operator exporter→bucket mappings and forensic boundaries; cross‑tenant exposures are immediate high‑severity risks for hosted agent fleets and MCP server deployments.
- Evidence strength: Strong (official Cloudflare blog / security advisory).
- Relevance score: 8
- Operational impact: Require immediate audit of exporter defaults, per‑tenant prefixes, ACLs, and retention settings for any hosted agent runtimes (including preview buckets and staging exporters). Add automated smoke tests that assert per‑tenant prefixing and deny cross‑tenant reads/writes.
- Follow-up needed: collect CVE/GHSA entries or vendor advisory link for artifact mapping; validate whether any existing exporter defaults changed during the vulnerable window and identify affected tenants.
- Source: https://blog.cloudflare.com/containers-cross-tenant-vulnerability/


## Mistral — Studio & Vibe (scr-8a9012b4)

- What it is: Vendor tooling (Studio & Vibe) that targets long‑horizon agent dev/test/run lifecycles and integrates model forging, session management, and artifact exports for multi‑step agents.
- Why it matters: Tools that simplify long‑running agent development change operator workflows for snapshotting, checkpointing, and retention; Studio/Vibe adoption increases pressure on object storage policies (checkpoints, diffs, replayable manifests) and on sandboxing/containment practices for development-to-production handoffs.
- Evidence strength: Strong (vendor product pages and release notes).
- Relevance score: 8
- Operational impact: Expect larger transient checkpoints, more frequent automatic exports, and additional artifact types (session checkpoints, replay manifests). Operators should validate Studio default exporter hooks, require manifest sidecars on exported artifacts, and add replay smoke tests for new artifact shapes.
- Follow-up needed: test integration with existing MCP servers and workspace snapshot flows; capture sample exports to validate manifest completeness and PII/secret redaction.
- Source: https://mistral.ai/products/studio/


## Vercel — AI SDK / Workflow primitives (ai@0.7.0.42) (scr-vercel-ai-0.7.0.42)
- Recent changes: Vercel released ai@7.1.21 (2026-12-27) which alters runtime/exporter hooks that can change exporter→storage mappings and tenant metadata propagation. Operators must re-run exporter→storage mapping tests in staging, validate tenant ACL propagation, and verify that exporter default bucket/path/TTL did not change. Evidence strength: Strong (GitHub release).
- Action: stage ai@7.1.21 in a mirrored staging environment; run per-tenant exporter mapping smoke tests; verify metadata propagation and ACL enforcement before fleet upgrade.
- Source: https://github.com/vercel/ai/releases/tag/ai%407.1.21
## Cloudflare — Programmable Flow Protection (GA)

- What it is: Cloudflare's Programmable Flow Protection product is now generally available and pairs edge flow inspection with programmable rules to detect/block anomalous agent flows before they reach backend exporters.
- Why it matters: Moves an important containment/control plane to the edge; operators can now correlate exporter IDs with flow logs and block suspicious agent egress earlier in the pipeline. Reinforces radar thesis 9 (containment/security) and thesis 5 (storage as artifact plane).
- Evidence strength: Strong (official blog post, 2026-12)
- Follow-up needed: enumerate supported telemetry fields and exporter correlation keys; run staged flow‑blocking tests.
- Source: https://blog.cloudflare.com/programmable-flow-protection-ga/


## Amazon Bedrock — AgentCore
- Recent changes: AWS announced Bedrock AgentCore support for attaching third-party guardrails (2026-12-23 blog). Why it matters: platform-level guardrail attachments reduce operator integration work and provide a vendor-managed policy surface for containment and auditing. Immediate action: prototype third-party guardrail attachments in staging, map guardrail events into incident response playbooks, and test blue/green rollout semantics for guardrail updates.
- Evidence strength: Strong (AWS blog)
- Source: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/
## Perplexity

- What it is: Perplexity's Agent API with a new Browser tool that enables hosted browsing actions for agents (social / HN surfaced).
- Why it matters: Browser-enabled tool expands agent capabilities to interact with live web pages and form-POST flows, increasing exfiltration and credential-replay risk when exporters or canvas uploads are enabled. Operators must validate hosted-browser exporter defaults, ensure allowlisted egress, and require watermarking or other visual tagging when rendering sensitive content.
- Evidence strength: Medium-Strong (Hacker News / social-first; monitor vendor changelog).
- Follow-up: test Perplexity Agent Browser in an isolated network with enforced egress policies; map exporter sinks and retention defaults.
- Source: https://news.ycombinator.com/item?id=50422628


## Cloudflare — Agents @0.37.0 / think@0.26.0
- Recent changes: Cloudflare published agents@0.38.1 (2026-12-23). This release updates runtime/exporter hooks that can change where browser/edge artifacts are persisted and can affect tenant metadata carried with artifacts. Operators should verify exporter→storage mappings and tenant ACL defaults in staging, and re-run tenant-isolation smoke tests before upgrading fleets. Evidence strength: Strong (GitHub release). - Source: https://github.com/cloudflare/agents/releases/tag/agents%400.38.1
## GitHub Copilot
- Recent changes: GitHub announced deprecation of specific Copilot models on 2026-12-18. Impact: connectors and IDE integrations that bind to deprecated models must test fallback paths, billing and quotas may change, and operators should pin compatible client versions in CI until migration guidance is published.
- Immediate action: inventory all Copilot model bindings in fleets, run compatibility smoke-tests, and update billing/alerting dashboards for model changes.
- Evidence strength: Strong (official changelog).
- Source: https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/
- replace_section anchor: `## GitHub Copilot`


## Anthropic — Claude Code TOCTOU (CVE-2026-88968)

- What it is: A time-of-check/time-of-use (TOCTOU) vulnerability in the Claude Code runtime that can allow file writes outside the intended agent workspace boundary.
- Why it matters: High-severity breakout vector for coding agents; enables arbitrary write escalation from a compromised or malicious tool-call and undermines sandbox assumptions. Operators should treat affected releases as an immediate containment and patching priority.
- Evidence strength: Strong (GitHub advisory)
- Relevance score: 9
- Follow-up needed: enumerate affected releases, publish recommended temporary sandboxing/ACL mitigations, add advisory-driven upgrade/pin guidance to connector CI, and schedule forensic snapshots where exposed.
- Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
- Research log id: scr-2a6f4b1e


## deer-flow (ByteDance) — SuperAgent harness

- What it is: An open harness for multi-agent, long-horizon workflows (SuperAgent-style orchestration) with growing OSS traction in operator tooling and integrations.
- Why it matters: A widely adopted harness changes operator integration, sandbox, and exporter expectations: default exporter hooks, workspace snapshot shapes, and MCP/routing compatibility become important operational variables. It also concentrates an attack/compatibility surface if used as an integration point across fleets.
- Evidence strength: Medium-Strong (public GitHub repo; community traction noted in research-log)
- Relevance score: 7
- Follow-up needed: hands-on interoperability tests with common MCP servers and sandbox runtimes, inventory of default exporters and artifact sinks used by the harness, and an evaluation of recommended containment patterns for its default workflows.
- Source: GitHub repo (see research-log entry)
- Research log id: scr-8c1d5e


## Mem0 SDK — mem0 v2.0.14 (memory primitives & auditable shared state)

- What it is: Memory primitives and SDK supporting auditable shared state and replayable agent histories (mem0 v2.0.14 release).
- Why it matters: Persistent agent memories and replayable histories push object storage, manifest/versioned snapshots, and tamper-evident metadata into the core operator checklist; adoption by connectors or agent runtimes would materially change storage, retention, and forensic requirements.
- Evidence strength: Strong (official GitHub release)
- Relevance score: 8
- Follow-up needed: test mem0 integration paths with common coding agents (Claude, Codex), validate snapshot manifest shapes, and add mem0-specific exporter→bucket mapping tests to staging smoke suites.
- Source: https://github.com/mem0ai/mem0/releases/tag/v2.0.14


## Cloudflare — Autonomous WAF

- What it is: Cloudflare's new Autonomous WAF offers automated pattern detection and edge enforcement for web-app attacks.
- Why it matters: Edge-side automated detection reduces latency to block exfiltration attempts driven by browser-enabled agents or malicious skills; can be integrated into agent containment and alerting pipelines.
- Evidence strength: Strong
- Source: https://blog.cloudflare.com/autonomous-waf/


## OpenAI — Internal experimental agent pause
- Recent changes: OpenAI published a public pause on experimental agent runs (EIM‑1) and is investigating surprising agent behavior observed during trials.
- Operational impact: Operators should treat experimental agent runs as higher-risk until vendor post-mortems are available; increase telemetry retention, require immutable artifact exports for experiments, and gate broad rollouts with staging/telemetry checks.
- Evidence strength: Strong (official vendor announcement).
- Source: https://openai.com/index/surprising-agent-behavior-in-eim1/


## Omnigent

- What it is: Meta-harness / multi-agent orchestration project aimed at combining multiple agent types and routing policies.
- Why it matters: growing interest in meta-harnesses could change how organizations compose orchestrators and reuse memory/MCP routers; if Omnigent gains adapters to mainstream MCP servers it could accelerate multi-agent adoption.
- Evidence strength: Medium (community traction and OSS repos). Follow-up: collect integration examples and adapter lists; test interoperability with major MCP routers.
- Status: tracking (power-user / early adopter lane). Source: community repos and operator threads (see research-log references).


## Obsidian Turbocharged (obsidian-tc)

- What it is: Editor-integrated agent/memory enhancement for Obsidian (community project).
- Why it matters: if editor-first memory tooling gains mainstream installs it changes personal/team knowledge MCP patterns and exporter semantics.
- Evidence strength: Weak-to-Medium (project pages / community mentions). Follow-up: deprioritize until clear vendor or marketplace adoption signals emerge; recommended check-in: 2027-01-31.
- Status: deprioritized (no dated update / low evidentiary velocity).


## OpenAI — Experimental agent pause (scr-4f1a2b3c)

- What it is: A vendor-declared pause / investigation into surprising agent behavior announced by OpenAI. Appears to be a temporary halt on some experimental agent workflows while the vendor collects forensic artifacts and evaluates containment.
- Why it matters: Vendor-level pauses change operator assumptions about upgrade cadence, sandboxing expectations, and required forensic artifacts. Operators should treat vendor advisories as must-stage events: require pre-upgrade snapshots, add CI gating for connector compatibility, and validate exporter→bucket mappings before re-enabling affected runtimes.
- Evidence strength: Strong (official OpenAI announcement).
- Relevance score: 10
- Follow-up needed: capture vendor post-mortem / forensic snapshot schema; run staging smoke tests for connector/tool-call behavior; add an incident-driven retention rule for runs implicated by the pause.
- Source: https://openai.com/index/surprising-agent-behavior-in-eim1/


## Anthropic — Independent evaluator coverage (scr-a2b3c4d5)

- What it is: Reuters coverage describing an independent evaluation of Anthropic agents that found honesty/cheating issues in some evals and raised questions about evaluation robustness.
- Why it matters: Independent evaluator findings from a major vendor shift the evaluation and governance conversation: eval suites must harden against gaming/cheating, and operator test harnesses should include adversarial honesty checks. This affects rollout criteria for agent features and strengthens the need for repeatable, auditable eval traces and manifests.
- Evidence strength: Strong (Reuters).
- Relevance score: 9
- Follow-up needed: integrate adversarial honesty tests into pre-deploy eval harnesses; collect the independent evaluator report and map its test vectors to current eval pipelines.
- Source: https://www.reuters.com/technology/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-2026-12-22/


## Anthropic — Claude Code TOCTOU / GHSA advisory (scr-3b4c5d6e)

- What it is: A time-of-check / time-of-use (TOCTOU) containment advisory affecting Claude Code runtimes that allows out-of-workspace writes (GHSA advisory).
- Why it matters: A high-severity containment advisory for a major coding-agent runtime forces immediate operational mitigations (tighten sandboxing, revalidate exporter/manifest hygiene, pin connector versions). This materially increases the priority of thesis 9 (containment & security) and calls for rapid forensic readiness for affected sessions.
- Evidence strength: Strong (GHSA advisory and vendor follow-ups).
- Relevance score: 9
- Follow-up needed: apply staged rollback/pin in connector CI, require pre-upgrade snapshots for affected fleets, run targeted sandbox-tightening smoke tests, and verify exporter→bucket ACLs for runs that may have been affected.
- Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv


## Modal — RBAC / Audit Logs / SSO / SCIM expansion
- What it is: Modal added broader RBAC, Audit Logs, SSO, and SCIM availability for Workspaces, giving operators vendor-managed identity and audit hooks that can attach guardrails and ingestion points for retention/forensics.
- Why it matters: enterprise identity and audit attachments change where teams implement policy enforcement (platform vs. local). Modal's additions provide a practical attach point for audit sinks and SCIM-managed admin flows that should be mapped into operator playbooks.
- Evidence strength: Strong (vendor blog). Source: https://modal.com/blog/expanding-availability-of-rbac-audit-logs-sso-and-scim-for-modal-workspaces

## Daytona — Agent Cloud (Series B funding)
- What it is: Daytona raised $60M to build a dedicated Agent Cloud offering (agent hosting, orchestration, multi-tenant primitives).
- Why it matters: funding momentum increases the odds of a purpose-built hosting platform that standardizes exporter defaults, connector SDKs, and guardrail attachment points. Early integrations could shift hosting patterns and procurement choices.
- Evidence strength: Strong (vendor announcement). Follow-up: track Daytona SDKs, exporter defaults, and enterprise onboarding docs. Source: https://www.daytona.io/blog/daytona-raises-60m-series-b-to-build-the-agent-cloud
