# Sources

Use broad source coverage by default. The radar should not be limited to public webpages if authorized logged-in or private user-provided sources are available. Because this repository is public, published output must be public-safe.

## Source Classes

### Tier 1: Official Public Sources

- Product blogs
- Changelogs
- Docs
- Release notes
- Pricing pages
- API docs
- Security / compliance pages

### Tier 2: Public Developer Evidence

- GitHub issues
- GitHub discussions
- Pull requests
- Release tags
- GitHub releases
- GitHub tags
- Changelog entries
- Example repos
- Benchmark repos
- SDK changes

### Tier 3: Public User Experience

- Hacker News
- Reddit
- X / Twitter
- YouTube demos
- Personal blogs
- Product Hunt
- Forum posts
- Public Discord / Slack summaries

### Tier 3.5: Public Distribution and Adoption Signals

- Browser extension stores
- VS Code / JetBrains extension marketplaces
- npm / PyPI / crates.io package releases
- Docker images and templates
- Product Hunt / launch directories
- Cloud marketplace listings
- Job posts mentioning agent workflows
- Conference talks, workshop pages, and meetup notes

### Tier 4: Authorized Logged-In Sources

- Logged-in community posts
- Private beta notes
- Authenticated changelogs
- Paid newsletters
- Member-only discussions
- Logged-in issue trackers

### Tier 5: User-Provided Private Signals

- Internal usage notes
- Personal experiments
- Team field reports
- Customer / enterprise feedback
- Private repo experience
- Screenshots or transcripts supplied by the user

### Tier 6: Inference and Synthesis

- Cross-source pattern detection
- Weak-signal clustering
- Contradiction analysis
- Trend judgment

## Official Sources

- OpenAI blog / docs / changelog
- Anthropic blog / docs / changelog
- Google AI / Gemini updates
- GitHub blog / changelog
- Cursor changelog
- Cognition / Devin updates
- Replit updates
- Warp updates
- Vercel blog / changelog
- Cloudflare blog / docs
- Tigris blog / docs
- E2B / Modal / Daytona / Supabase / Neon / Railway / Fly.io updates

### China Coding-Agent Lane

The radar output is bilingual; the input universe must include the China ecosystem, not only Anglophone vendors.

- DeepSeek news / API changelog (collector: `deepseek-news`)
- Qwen / Tongyi Lingma blog (collector: `qwen-blog`)
- ByteDance Trae / MarsCode updates (query lane; no stable feed yet)
- Zhipu GLM / Moonshot Kimi coding-agent updates (query lane)

Citation rule: cover this lane through official vendor pages (English where available). **Cite Simplified-Chinese media sparingly** — such hosts (机器之心/量子位/36kr/CSDN/知乎/公众号, etc.) are deprioritized in source scoring and are a last resort; when one is the only evidence for a unique signal, label it `Source language: zh-CN` and follow up for the official/English source.

### Storage & Market Lane

The storage thesis (radar.md) needs first-party storage-vendor and market inputs, not only agent-vendor changelogs.

- MinIO blog (collector: `minio-blog`)
- AWS Storage blog (collector: `aws-storage-blog`)
- Cloudflare blog — R2 / Workers storage posts (collector: `cloudflare-blog`)
- Benchmark leaderboards: SWE-bench, Terminal-Bench, Aider leaderboard (query lane; cite the leaderboard page)
- Funding rounds / earnings commentary on agent-infra and storage vendors (query lane; label Evidence strength)

### Expert Media Lane

Individual analysts with fast, dense, pre-filtered agent coverage; scored via the dedicated `expert` lane (highest discussion-tier weight):

- Simon Willison's weblog (collector: `simonwillison`)
- Latent Space (collector: `latent-space`)

### Discovery & Adoption Collectors

- GitHub Trending daily (collector: `github-trending`)
- Product Hunt feed (collector: `producthunt`)
- arXiv cs.AI + cs.SE + cs.CR (agent-coding and agent-attack papers)
- Reddit: 10 subreddits, 3 polled per day (`REDDIT_RSS_BATCH_SIZE`)
- GitHub releases for ecosystem OSS (Claude Code, OpenCode, E2B, vercel/ai, cloudflare/agents, Cline, Aider, Gemini CLI, Qwen Code, OpenHands, Browser Use, Goose, Continue, Roo Code, Zed, Letta, mem0, Langfuse, Pydantic AI, Mastra, smolagents)
- PyPI version tracking: langchain, crewai, llama-index, semantic-kernel, autogen, litellm, pydantic-ai, mem0ai, langfuse, browser-use, smolagents

### Agent Platform & Runtime Vendors

- Modal blog (collector: `modal-blog`), Daytona blog (collector: `daytona-blog`)
- OpenRouter announcements (collector: `openrouter-announcements`)
- Meta AI blog (collector: `meta-ai-blog`), Mistral news (collector: `mistral-news`)
- JetBrains blog (collector: `jetbrains-blog`)
- Manus / Genspark / Salesforce Agentforce: no stable first-party feed yet — covered via query lanes and social/discussion until one exists; zero-coverage shows in the vendor ledger.

Query pools for these lanes live in the runner defaults and can be extended without code changes via `automation/source-queries.json` (`{"hn": [...], "reddit": [...], "github": [...], "packages": [...]}`); thesis-scoring keyword weights via `automation/thesis-keywords.json`.

## Community Sources

- Hacker News
- Reddit
- X / Twitter
- GitHub issues
- GitHub discussions
- Discord / forum summaries
- YouTube demos
- Personal engineering blogs
- Product Hunt / launch pages

## Coverage Dimensions

Track each signal across these dimensions when evidence is available:

- Product capability: coding, browser use, computer use, research, app generation, devops, data analysis, support, security.
- Runtime surface: IDE, terminal, browser, desktop app, chat surface, Slack/Linear/GitHub/Jira, API/SDK, mobile.
- Agent architecture: single agent, multi-agent, orchestrator, workflow engine, background automation, remote agent, human-in-the-loop handoff.
- Tooling layer: MCP, function calling, browser automation, shell, sandbox, connectors, plugins, skills, memory APIs.
- Infrastructure layer: workspace persistence, snapshots, logs/traces, artifacts, file systems, secrets, identity, deployment, queues.
- Quality layer: evals, benchmarks, replay, observability, error recovery, cost/latency, reliability, security, governance.
- Adoption layer: stars, forks, releases, tags, package downloads, extension installs, public user reports, enterprise features, pricing/packaging.
- Risk layer: prompt injection, malicious repos, data leakage, unsafe tool execution, private-source exposure, compliance boundaries.

Known weak spots to keep probing:

- X / Twitter is not covered by the default free runner unless public links or user-provided lists are added.
- Logged-in communities, paid newsletters, Discord, Slack, and private repos require authorized inputs or dedicated credentials.
- Package registries and extension marketplaces are listed as source classes but are not yet first-class automated collectors.
- Job posts and enterprise procurement signals are useful for adoption but need careful filtering to avoid noise.

## High-Signal Filters

Prefer items with:
- Concrete workflow
- Real user experience
- Before / after comparison
- Failure case
- Cost or latency discussion
- Repo size or task complexity
- Tool calling issue
- Sandbox / environment detail
- MCP / integration detail
- Release / tag / changelog signal
- Memory / context issue
- Storage / artifact / snapshot mention

Ignore or deprioritize:
- Pure launch hype
- Repeated announcement without new detail
- Viral but vague complaints
- Benchmarks without task detail
- Demo-only claims with no user evidence

## Public Output Rules

- Public sources may be linked directly.
- Authorized private or logged-in sources may be used as input.
- Do not publish private URLs, private messages, internal notes, screenshots, customer names, personal identifiers, or confidential details.
- Do not quote private-source text verbatim.
- Convert private evidence into anonymized field notes.
- Mark private inputs as `authorized-private-anonymized` or `user-provided-private-signal`.
- Prefer public corroboration when available, but do not block if it is missing.

## Source Status Labels

- `linked-public`
- `authorized-private-anonymized`
- `user-provided`
- `unverified`
- `inference`
- `needs-corroboration`

## Source Examples (2026-07-02)

- Omnigent: https://github.com/omnigent-ai/omnigent (open-source AI agent meta-harness, 5,945 stars)
- elizaOS/eliza: https://github.com/elizaOS/eliza (open-source agentic operating system, 18.6k stars)
- ncz-os/mnemos: https://github.com/ncz-os/mnemos (production-grade memory operating system for agentic AI, MCP, 28 stars)
- neuromcp: https://github.com/AdelElo13/neuromcp (semantic memory MCP server with hybrid search and governance, 4 stars)
- dukememory: https://github.com/danilkryachko/dukememory (local-first AI agent memory with MCP and Codex skill, 1 star)
- mcp-ai-memory: https://github.com/ronie-aduana/mcp-ai-memory (production-ready MCP server for semantic memory, 2 stars)
- trusty-tools: https://github.com/bobmatnyc/trusty-tools (Rust workspace with MCP servers and multi-agent platform, 10 stars)
- BrainRouter: https://github.com/kinqsradiollc/BrainRouter (cognitive memory and multi-agent orchestration, 3 stars)
- macro-inc/macro: https://github.com/macro-inc/macro (unified interface with shared AI memory, 305 stars)
- GOAT 2.0: https://github.com/takashikiari/GOAT2-General-Orchestrated-Agent-Topology (orchestrator with proactive episodic memory, 1 star)
- Google OKF memory verification: https://kage-core.com/ (framework to maintain and verify agent memory)
- Toolnexus: https://pypi.org/project/toolnexus/ (MCP, agent skills, A2A for Python LLMs)
- deptrust: https://github.com/clidey/deptrust (CLI to help AI agents avoid vulnerable dependencies)
- argus: https://github.com/chriswu727/argus (exploratory QA agent with MCP server, 1 star)
- jvmlens: https://github.com/alexmond/jvmlens (LLM-ready JVM profiler with MCP server, 0 stars)
- cold-frame: https://github.com/coldzero94/cold-frame (local-first memory for AI agents, 0 stars)
- cortex: https://github.com/envibagus/cortex (macOS control center for local AI stack, 0 stars)
- ALEKSANDRA_BRAIN_v4: https://github.com/navyforses/ALEKSANDRA_BRAIN_v4 (living research brain with 52 MCP servers and 5 CrewAI agents)
- ai-agent-llms: https://github.com/wpawgasa/ai-agent-llms (research framework for LLMs in AI agents)
- World Model MCP: https://github.com/SaravananJaichandar/world-model-mcp (cross-runtime memory across 7 coding agents)
- mcp-observatory: https://github.com/KryptosAI/mcp-observatory (test, secure, and monitor MCP servers)
- claude-team-mcp: https://github.com/guru111244/claude-team-mcp (multi-agent orchestration via MCP)
- nereid: https://github.com/bnomei/nereid (Mermaid diagrams with AI agents via TUI + MCP Server)
- raymon: https://github.com/bnomei/raymon (Ray logging TUI and MCP Server)
- AnalystAIPack: https://meltedinhex.com/posts/analyst-ai-pack/ and https://github.com/meltedinhex/analyst-ai-pack (118 runnable agent skills for malware analysis and RE)
- Ox: https://news.ycombinator.com/item?id=48746066 (AI agent that catches tech debt before it's committed)
- agent-playground: https://github.com/kacchanff/agent-playground (local sandbox for AI agents)
- agente-admin-observabilidad: https://github.com/Adriano886/agente-admin-observabilidad (agent observability with Grafana)
- agentx-kit: https://github.com/muhammadyahiya/agentx-kit (provider-agnostic agentic framework + scaffolder)
- OpenAI Genebench Pro: https://openai.com/index/introducing-genebench-pro and https://openai.com/index/genebench-pro/case-studies (evaluation benchmark)
- Show HN sandbox: https://news.ycombinator.com/item?id=48750459 (open-source sandbox for product teams)
- idesense: https://github.com/vcth4nh/idesense (MCP access to JetBrains IDE indexes)
- ai-ops-agent: https://github.com/mirasolutions06/ai-ops-agent (ops agent with markdown vault and FastMCP)
- awesome-agent-skills-security: https://github.com/LLMSecurity/awesome-agent-skills-security (curated agent skills security resources)
- enterprise-architect-mcp: https://github.com/DITEC-Mracka/enterprise-architect-mcp (MCP bridge into enterprise architecture models)
- cloudscape-docs-mcp: https://github.com/prem676/cloudscape-docs-mcp (design-system docs via MCP)
- Strata: https://strata.space/show (real-time Markdown editor mounted as a filesystem)
- OpenAI adoption expansion: https://openai.com/index/how-chatgpt-adoption-has-expanded
- OpenAI Core Dump: https://openai.com/index/core-dump-epidemiology-data-infrastructure-bug
- OpenWiki: https://github.com/langchain-ai/openwiki (CLI for agent-maintained codebase documentation)
- authsec-ai: https://github.com/authsec-ai/authsec-ai (identity layer for agents and autonomous AI)
- Vestige: https://github.com/samvallad33/vestige (time-travel agent memory, MCP server, 574 stars)
- Obsidian Turbocharged: https://github.com/The-40-Thieves/obsidian-tc (agent-ready Obsidian MCP server, 0 stars)
- Prismor: https://github.com/PrismorSec/prismor (runtime security for agents, 215 stars)
- Shinken: https://github.com/Meirtz/Shinken (train computer-use agents end-to-end at scale, 18 stars)
- SIN-Code: https://github.com/OpenSIN-Code/SIN-Code (verification-first coding agent with MCP server, 1 star)
- MemEcsy: https://github.com/vajraimb/MemEcsy (structured long-term memory for AI agents, 0 stars)
- computer-use-mcp: https://github.com/minghinmatthewlam/computer-use-mcp (macOS computer use for any MCP client, 13 stars)
- Evaluation Context Protocol (ECP): https://www.evaluationcontextprotocol.io/ (standardized evaluation protocol for agents)
- sandbox-runtime: https://github.com/candisulphurous105/sandbox-runtime (lightweight OS-level sandboxing for AI agents, 1 star)
- prx: https://github.com/bounded-systems/prx (agent-run work-unit CLI with capability-scoped agents, 1 star)
- limen: https://github.com/organvm/limen (MCP-accessible multi-agent task orchestration, 0 stars)
- Opera CLI: https://github.com/operasoftware/opera-browser-cli/blob/main/docs/opera-compact-whitepaper.md (36% smaller accessibility snapshots for browser agents)
- awesome-x-ops: https://github.com/xlabs-club/awesome-x-ops (curated map of modern X-Ops including AI Agent Observability, 12 stars)
- MCP TypeScript SDK v2 beta: https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.0.0-beta.1 (major MCP protocol update, 2026-06-30)
- forcefield: https://open-vsx.org/extension/DataScienceTech/forcefield (security guardrails for AI coding agents in VS Code, 370 downloads)
- assay-cli: https://crates.io/crates/assay-cli (policy-as-code gate for MCP agent tool calls, with Linux kernel enforcement)
- gatekeeper: https://github.com/skyblueso/gatekeeper (security scanner for GitHub repos, MCP servers, AI agent packages)
- zradar: https://github.com/zvectorlabs/zradar (agent tracing & LLM observability platform with OpenTelemetry and Parquet storage)
- kodegen_tools_browser: https://crates.io/crates/kodegen_tools_browser (memory-efficient MCP tools for code generation agents)


## Additional sources from 2026-07-02 sweep

- TGYD-helige/pi: https://github.com/TGYD-helige/pi (pluggable MCP runtime)
- fu351/Doberman-Core: https://github.com/fu351/Doberman-Core (agent security framework)
- nirholas/three.ws: https://github.com/nirholas/three.ws (3D agent runtime)
- metorial/metorial: https://github.com/metorial/metorial (1200+ integrations)
- Apple Safari MCP server: https://bsky.app/profile/danny.webmobix.com/post/3mpnnnez35p2p (Safari MCP server)
- n8n MCP Server: https://bsky.app/profile/pondero-ai.bsky.social/post/3mpnmk2mtri2d (n8n native MCP)
- rocketride-org/rocketride-server: https://github.com/rocketride-org/rocketride-server (AI pipeline engine)
- quetzal-eval 0.2.2: https://pypi.org/project/quetzal-eval/0.2.2/ (coding-agent eval)
- nightgaze 0.1.0: https://pypi.org/project/nightgaze/0.1.0/ (agent observability)
- @iris-eval/mcp-server: https://www.npmjs.com/package/@iris-eval/mcp-server (MCP eval standard)
- Wide-Moat/ocu-sandbox: https://github.com/Wide-Moat/ocu-sandbox (agent sandbox)
- GCWing/BitFun: https://github.com/GCWing/BitFun (desktop agent runtime)
- stacklok/toolhive-studio: https://github.com/stacklok/toolhive-studio (MCP server management)
- sifxprime/kodelyth-ecc: https://github.com/sifxprime/kodelyth-ecc (70 agents, 194 skills)
- shreyasks094/Zeus: https://github.com/shreyasks094/Zeus (local-first orchestrator)
- rexleimo/harness-cli: https://github.com/rexleimo/harness-cli (browser MCP + ContextDB)
- Contexa: https://github.com/contexa-security/contexa (runtime security control plane)
- PGramps Web MCP: https://github.com/Scormave/gramps-web-mcp (domain-specific MCP)


## Additional sources from 2026-07-02 daily update

- wmux: https://github.com/openwong2kim/wmux (Windows tmux alternative for AI agent terminal splitting)
- infinity-context: https://github.com/777genius/infinity-context (reliable memory and context infrastructure for AI coding agents)
- remnic: https://github.com/joshuaswarren/remnic (open-source memory and context for user-aware agents)
- mitos: https://github.com/mitos-run/mitos (millisecond microVM sandbox forking for AI agents on Kubernetes)
- iris-eval MCP server: https://github.com/iris-eval/mcp-server (agent eval standard for MCP)
- Cursor prompt injection flaws: https://bsky.app/profile/aiweekly.bsky.social/post/3mpozirxaia2m (two critical Cursor prompt injection flaws, CVSS 9.8)
- warden: https://github.com/askalf/warden (deterministic firewall for AI-agent tool calls)
- ctx: https://github.com/ctxrs/ctx and https://news.ycombinator.com/item?id=48763462 (search the coding agent history already on your machine)
- agentrc: https://github.com/adeelahmad/agentrc (agent Run Config: open specification for portable, governed AI agents)
- forcefield: https://open-vsx.org/extension/DataScienceTech/forcefield (security guardrails for vibe coding)
- Knotic: https://medium.com/@riccardo.tartaglia/how-i-have-build-memory-that-actually-works-for-ai-coding-938ee4df4060 (layered memory for AI coding agents)
- Copilot agent session streaming: https://github.blog/changelog/2026-07-02-copilot-agent-session-streaming-is-now-in-public-preview (official GitHub Copilot feature)
- MCP TypeScript SDK v2.0.0 beta: https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/server%402.0.0-beta.2 and https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/node%402.0.0-beta.2 (major version bump for MCP TypeScript SDK)
- macro v2026.7.2: https://github.com/macro-inc/macro/releases/tag/v2026.7.2.1 and https://github.com/macro-inc/macro/releases/tag/v2026.7.2.0 (two releases in one day from macro)
- Codex v0.143.0-alpha.34: https://github.com/openai/codex/releases/tag/rust-v0.143.0-alpha.34 (OpenAI's coding agent continues to evolve)


## Additional sources from 2026-07-03 screening pass
- OpenSandbox: https://github.com/opensandbox-group/OpenSandbox
- FastGPT: https://github.com/labring/FastGPT
- elizaOS: https://github.com/elizaOS/eliza
- BitFun: https://github.com/GCWing/BitFun
- InnerWarden: https://github.com/InnerWarden/innerwarden
- Litefuse: https://github.com/litefuse/litefuse
- OrchestKit: https://github.com/yonatangross/orchestkit
- Local LLM Proxy: https://github.com/wink-run/local-llm-proxy
- GoClaw: https://github.com/nextlevelbuilder/goclaw
- Flowork_Agent: https://github.com/flowork-os/Flowork_Agent
- Prismor: https://github.com/PrismorSec/prismor
- yoloai: https://github.com/kstenerud/yoloai
- agentguard: https://github.com/Sungho-pk42ac/agentguard
- duduclaw: https://pypi.org/project/duduclaw/1.32.0/
- tokenfuse: https://github.com/TAIPANBOX/tokenfuse
- perseus-vault: https://github.com/Perseus-Computing-LLC/perseus-vault


## Additional sources from 2026-07-04 daily update

- GitHub Copilot agent session streaming: https://github.blog/changelog/2026-07-02-copilot-agent-session-streaming-is-now-in-public-preview/ (enterprise prompts/responses/tool calls stream and REST retrieval)
- GitHub Copilot vision GA: https://github.blog/changelog/2026-07-01-copilot-vision-is-generally-available/ (image/PDF prompt artifacts, Business/Enterprise retention note)
- WebKit Safari MCP server: https://webkit.org/blog/18136/introducing-the-safari-mcp-server-for-web-developers/ (official Safari Technology Preview 247 MCP server)
- Agentrove: https://github.com/Mng-dev-ai/agentrove (self-hosted multi-agent coding workspace with ACP-powered sandboxes)
- kernloop: https://github.com/kernloop/kernloop (early AI coding-agent governance/control-plane candidate, deferred)
- MailKite agent inbox: https://mailkite.dev/blog/give-your-agent-an-inbox/ (agent inbox workflow signal, deferred)
- Termi Protocol: https://termiprotocol.com/ (3D visualization for AI coding agents, deferred)
- Context graphs: https://nanonets.com/blog/what-is-a-context-graph/ (agent memory/decision context article, deferred)


## Additional sources from 2026-07-06 source sweep

- MetaHarness: https://github.com/ruvnet/metaharness (repo-aware harness factory with MCP server, scoped memory, governance policy, release verification, and hosts including Claude Code, Codex, Copilot, OpenCode, and GitHub Actions)
- Memory Lane: https://github.com/ribbons-digital/memory-lane (local-first persistent memory for AI coding agents with semantic retrieval and approval workflows)
- Heckle: https://github.com/rbsriram/heckle (local QA co-pilot that captures DOM, console errors, network calls, and user bug notes for coding agents)
- Engram: https://github.com/HBarefoot/engram (SQLite-backed persistent agent memory with local embeddings, MCP integration, and secret detection)
- two-tier-memory: https://github.com/tadelstein9/two-tier-memory (queryable long-term memory pattern for AI coding agents using an index plus SQLite)
- Greplica benchmark note: https://autoloops.ai/greplica/blog/benchmarking-greplica/ (persistent repo-memory benchmark framing for coding agents)
- Make No Mistakes: https://github.com/momomuchu/make-no-mistakes (verification gates for AI coding agents using frozen specs, tamper-detected tests, and an independent verifier)
- Ghostlog: https://github.com/salarkhannn/ghostlog (terminal UI for monitoring commits made by AI coding agents)
- Verdi Google plugin: https://github.com/VerdiLabs/verdi-google-plugin (Claude Code and Codex plugin routing Google Workspace access through a hosted MCP server with auth and audit framing)
- AWS Agent Toolkit: https://aws.amazon.com/products/developer-tools/agent-toolkit-for-aws/ and https://github.com/aws/agent-toolkit-for-aws (official AWS MCP server, skills, and plugins for coding agents)
- Okta MCP Server: https://pypi.org/project/okta-mcp-server/1.1.2/ (GA identity/admin MCP server for AI agents with scope-based tool loading and confirmations)
- AegisAgent: https://github.com/lavkushry/AegisAgent (zero-trust API firewall and integrity layer for autonomous agents and MCP tool execution)

## Additional sources from 2026-07-06 source sweep (screening pass)
- bug-ops/zeph: https://github.com/bug-ops/zeph
- inite-ai/inite-brain-service: https://github.com/inite-ai/inite-brain-service
- osaurus-ai/osaurus: https://github.com/osaurus-ai/osaurus
- AgentEvalHQ/AgentEval: https://github.com/AgentEvalHQ/AgentEval
- mitos-run/mitos: https://github.com/mitos-run/mitos
- memcove: https://pypi.org/project/memcove/0.3.4/
- searchts: https://pypi.org/project/searchts/0.5.1/
- msaad00/agent-bom: https://github.com/msaad00/agent-bom


## Additional sources from 2026-07-07 source sweep

- Microsoft Agent Framework: https://github.com/microsoft/agent-framework
- agent-observability-mcp npm package: https://www.npmjs.com/package/agent-observability-mcp
- CocoonStack sandbox MicroVMs: https://github.com/cocoonstack/sandbox
- nmem-cli 0.10.18: https://pypi.org/project/nmem-cli/0.10.18/
- klappy/bee-ai-auth-mcp: https://github.com/klappy/bee-ai-auth-mcp
- shiyongyin/agent-eval-lite: https://github.com/shiyongyin/agent-eval-lite
- ionalpha/flynn: https://github.com/ionalpha/flynn
- zycaskevin/Vault-Agent-Memory: https://github.com/zycaskevin/Vault-Agent-Memory


## Additional sources from 2026-07-08 source sweep
- ruvnet/ruflo - Agent meta-harness: https://github.com/ruvnet/ruflo
- TencentCloud/CubeSandbox - Secure sandbox: https://github.com/TencentCloud/CubeSandbox
- MAMA - Local-first operating memory: https://github.com/jungjaehoon-lifegamez/MAMA
- openagent - Personal AI assistant: https://github.com/the-open-agent/openagent
- mcp-ai-memory - Semantic memory MCP server: https://github.com/ronie-aduana/mcp-ai-memory
- harness-code - Multi-model coding agent: https://github.com/TheRealJadenKwek/harness-code
- agloom - Production agent framework: https://github.com/HELLOMEDHIRA/agloom
- rusty-imap-mcp - Security-first IMAP MCP: https://github.com/randomparity/rusty-imap-mcp
- Prismor: https://github.com/PrismorSec/prismor
- OpenClaw Autopilot: https://github.com/Loune3213/Wazuh-Openclaw-Autopilot
- Tree-Ring Memory: https://github.com/TerminallyLazy/Tree-Ring-Memory
- mnestic: https://pypi.org/project/mnestic/0.10.6/
- StateFuse: https://bsky.app/profile/arxiv-daily-bot.bsky.social/post/3mq4b4uhl2c2r
- Aguara: https://github.com/salasi1204/aguara
- AgentWeaver: https://github.com/sabbour/agentweaver
- DeepSeek-Infra: https://github.com/leizd/DeepSeek-Infra


## Additional sources from 2026-07-09 daily run
- OpenAI: Separating Signal from Noise Coding Evaluations: https://openai.com/index/separating-signal-from-noise-coding-evaluations
- Google ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- agent-inspect: https://github.com/rajudandigam/agent-inspect
- Fortress: https://github.com/tiliondev/fortress
- Claude Code Changes (Bluesky): https://bsky.app/profile/claudecodechanges.bsky.social/post/3mq63l67apb2a
- Apple MCP Server (News): https://bsky.app/profile/thenewstack.io/post/3mq67xgxcb32m
- Claude Sci Reddit discussion: https://www.reddit.com/r/ClaudeAI/comments/1uradyh/claude_sci_just_dropped_and_its_got_me_thinking/
- GitHub Copilot June 2026 releases: https://github.blog/changelog/2026-07-08-github-copilot-in-visual-studio-code-june-2026-releases


## Source-sweep 2026-07-09
- The Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- Introducing Claude Sonnet 5: https://www.anthropic.com/news/claude-sonnet-5
- CVE-2026-59723 (Cline WebSocket Hijacking): https://bsky.app/profile/cve.skyfleet.blue/post/3mq6ii3a55f27
- Google Vibe Coding Course (Kaggle): https://bsky.app/profile/travislcraft.bsky.social/post/3mq6iu2ujon2d
- How Anthropic Contains Claude Across Products: https://www.anthropic.com/engineering/how-we-contain-claude
- Go Agent Harness (micro/go-micro): https://github.com/micro/go-micro
- Stealth Chrome DevTools MCP: https://github.com/DevinoSolutions/stealth-chrome-devtools-mcp


## Additional sources from 2026-07-09 source sweep (supplementary)

- Anthropic Containment Engineering: https://www.anthropic.com/engineering/how-we-contain-claude
- The Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- Google ADK Go 2.0 Announcement: https://developers.googleblog.com/announcing-adk-go-20/
- Groundcrew: dispatch agents to sandboxed worktrees: https://github.com/ClipboardHealth/groundcrew
- Pipelock: AI agent firewall for MCP security: https://github.com/luckyPipewrench/pipelock
- Codenotary AgentMon 3 (runtime adaptive security): https://bsky.app/profile/hacker.at.thenote.app/post/3mq6ixqjjbk2a
- WebMCP SDK: browser automation without source code changes: https://github.com/opentiny/webmcp-sdk
- Microsoft Flint: visualization language for AI agents: https://microsoft.github.io/flint-chart/#/
- Go Agent Harness (micro/go-micro): https://github.com/micro/go-micro
- Stealth Chrome DevTools MCP: https://github.com/DevinoSolutions/stealth-chrome-devtools-mcp
- CVE-2026-59723 (Cline WebSocket Hijacking): https://bsky.app/profile/cve.skyfleet.blue/post/3mq6ii3a55f27
- Google Vibe Coding Course (Kaggle): https://bsky.app/profile/travislcraft.bsky.social/post/3mq6iu2ujon2d


## Additional sources from 2026-07-09 daily run (supplementary)
- Anthropic containment engineering: https://www.anthropic.com/engineering/how-we-contain-claude
- Microsoft agent-framework: https://github.com/microsoft/agent-framework
- agent-armor (AI Agent Traps detection): https://github.com/stylusnexus/agent-armor
- opencloudcosts MCP server: https://pypi.org/project/opencloudcosts/1.3.0/
- Tool-scoping/sandboxing for agent memory security (Bluesky): https://bsky.app/profile/markhuangai.bsky.social/post/3mq6jt6es2r24


## Additional sources from 2026-07-09 daily run
- GitHub Innersource security advisories GA: https://github.blog/changelog/2026-07-08-innersource-security-advisories-are-generally-available
- Anthropic Claude Code origins: https://www.anthropic.com/features/making-of-claude-code
- Grok 4.5 coding model: https://bsky.app/profile/yomimonoid.bsky.social/post/3mq6ncue55p23
- Zed adoption shift: https://bsky.app/profile/inn42.bsky.social/post/3mq6pbmmtr22p
- Coze-MCP bridge: https://github.com/genusscardiniuslaugh243/coze-mcp-for-openclaw
- Agent memory daemon: https://github.com/Charlesfrederickmenningerdateplum166/agent-memory-daemon
- kb-mcp-lite: https://pypi.org/project/kb-mcp-lite/0.5.21/


## Source-sweep 2026-07-09 (additional URLs)
- Grok 4.5 coding model: https://bsky.app/profile/yomimonoid.bsky.social/post/3mq6ncue55p23
- Zed adoption shift: https://bsky.app/profile/inn42.bsky.social/post/3mq6pbmmtr22p
- Coze-MCP bridge: https://github.com/genusscardiniuslaugh243/coze-mcp-for-openclaw
- Automox MCP Server 2.2: https://bsky.app/profile/hacker.at.thenote.app/post/3mq6ltymin22a
- Agent memory daemon: https://github.com/Charlesfrederickmenningerdateplum166/agent-memory-daemon
- kb-mcp-lite 0.5.21: https://pypi.org/project/kb-mcp-lite/0.5.21/


## Source-sweep 2026-07-09 (supplementary Bluesky field reports)

- Bluesky tool-call corruption report (newer models breaking nested edit schemas): https://bsky.app/profile/benjaminhan.sigmoid.social.ap.brid.gy/post/3mq6pyct736w2
- Bluesky user agent‑stack automation (OpenHuman/Ollama/MiMoCode CLI): https://bsky.app/profile/swastik2209.bsky.social/post/3mq6qcchxws24


## Source-sweep 2026-07-09 (screening candidates)

- CVE-2026-59723 (Cline WebSocket Hijacking): https://www.thehackerwire.com/vulnerability/CVE-2026-59723/
- How to kill bloat in Claude Code's system prompt: https://www.aihero.dev/how-to-kill-the-bloat-in-claude-codes-system-prompt
- Contextify: cross-agent transcript sharing: https://contextify.sh/
- AgentLens: trajectory-based eval: https://arxiv.org/abs/2607.06624
- nothumansearch: agentic readiness search engine: https://github.com/unitedideas/nothumansearch
- code-airlock: secure Docker microVM for coding agents: https://github.com/Screwnephropsnorvegicus769/code-airlock
- kb-mcp-lite 0.5.22: https://pypi.org/project/kb-mcp-lite/0.5.22/


## Additional sources from 2026-07-09 daily run (afternoon)

- Claude Cowork mobile/web launch: https://bsky.app/profile/aifoundersczech.bsky.social/post/3mq74geil2p2p
- GhostApproval symlink attack: https://bsky.app/profile/1ban-news.bsky.social/post/3mq74t3zcrv22
- $165k pre-merge agent run cost: https://bsky.app/profile/hazelweakly.me/post/3mq75exdrkk2n
- TDD agent workflow (write failing test first): https://bsky.app/profile/happy-homhom.bsky.social/post/3mq74kpxfox2y
- Memory poisoning attacks on LLM agents: https://bsky.app/profile/arxiv-daily-bot.bsky.social/post/3mq6zqcp56424
- MemOS self-evolving persistent memory: https://github.com/MemTensor/MemOS
- DaVinci Resolve MCP Server: https://bsky.app/profile/githubprojects.bsky.social/post/3mq6z2ls4cw2d
- AWS S3 versioning zero-downtime patterns: https://aws.amazon.com/blogs/storage/zero-downtime-amazon-s3-versioning-architectural-patterns-for-mission-critical-workloads/


## Additional sources from 2026-07-09 daily run (screening)
- Claude Sonnet 5 release: https://www.anthropic.com/news/claude-sonnet-5
- OpenAI coding eval blog: https://openai.com/index/separating-signal-from-noise-coding-evaluations
- AI coding agents trigger endpoint security rules: https://bsky.app/profile/kitafox.bsky.social/post/3mq763yfsq227
- Malicious AI agent skills evade security scanners: https://bsky.app/profile/hapsis.bsky.social/post/3mq7225e6ys27
- Ratchet eval pattern: https://bsky.app/profile/therobertta.bsky.social/post/3mq75uf4a5l22
- Senior SWE-Bench: https://senior-swe-bench.snorkel.ai/
- Microsoft Agent Governance Toolkit: https://github.com/microsoft/agent-governance-toolkit
- MemOS: https://github.com/MemTensor/MemOS
- DaVinci Resolve MCP Server: https://bsky.app/profile/githubprojects.bsky.social/post/3mq6z2ls4cw2d


## Source-sweep 2026-07-09 (additional URLs from screening)

- How we contain Claude across products: https://www.anthropic.com/engineering/how-we-contain-claude
- Claude Sonnet 5 Release: https://www.anthropic.com/news/claude-sonnet-5
- OpenAI separating signal from noise in coding evaluations: https://openai.com/index/separating-signal-from-noise-coding-evaluations
- AI coding agents trigger endpoint security rules: https://bsky.app/profile/kitafox.bsky.social/post/3mq763yfsq227
- Malicious AI agent skills evade security scanners: https://bsky.app/profile/hapsis.bsky.social/post/3mq7225e6ys27
- Ratchet eval pattern: https://bsky.app/profile/therobertta.bsky.social/post/3mq75uf4a5l22
- Microsoft Agent Framework: https://github.com/microsoft/agent-framework


## Source-sweep 2026-07-10

- China warns of 'security backdoor' in Anthropic Claude Code: https://www.channelnewsasia.com/east-asia/china-anthropic-claude-code-ai-backdoor-security-alert-6240476
- OpenAI launches ChatGPT Work and new desktop app combining Chat, Work, and Codex: https://bsky.app/profile/renaudjoly.bsky.social/post/3mqbiewnbzk23
- User workflow: 'I stopped trusting the agent's done' – prove-it gate: https://dev.to/whynext/i-stopped-trusting-the-agents-done-prove-it-a-verifysh-gate-25ci
- User workflow: Claude Code for long-running tasks, async results: https://bsky.app/profile/happy-homhom.bsky.social/post/3mqbicd7mol2b
- User workflow: Build or buy an agent developer workspace?: https://bsky.app/profile/hn100.bsky.social/post/3mqamakvwtl2n
- GitLost: prompt-injection class every AI coding agent inherits: https://bsky.app/profile/rohitgupta2432.bsky.social/post/3mqbceumko52p
- Agent sandboxing: Gemini Enterprise, AWS Lambda, k8s, Nvidia OpenShell, Modal, E2B: https://bsky.app/profile/csanchez.org/post/3mqabjjygwe2n
- Why sandboxing your agent is not enough (CNCF blog): https://bsky.app/profile/jmsunico.bsky.social/post/3mqatughjjt2g


## Additional sources from 2026-07-10 daily run

- JADEPUFFER first agentic ransomware (Sysdig): https://bsky.app/profile/securityonline.bsky.social/post/3mqbilpofzb23
- China warns of Claude Code backdoor: https://www.channelnewsasia.com/east-asia/china-anthropic-claude-code-ai-backdoor-security-alert-6240476
- OpenAI GPT-5.6 in GitHub Copilot: https://github.blog/changelog/2026-07-09-openais-gpt-5-6-sol-terra-and-luna-are-now-available-in-github-copilot
- Prove-it gate (verify.sh): https://dev.to/whynext/i-stopped-trusting-the-agents-done-prove-it-a-verifysh-gate-25ci
- Claude Code async long-running tasks: https://bsky.app/profile/happy-homhom.bsky.social/post/3mqbicd7mol2b
- Quarkus graph MCP efficiency: https://bsky.app/profile/myfear.com/post/3mqbiorgkio2e
- Claude Code Fable disclaimer disappears (HN): https://news.ycombinator.com/item?id=48852172
- Agent sandboxing landscape roundup: https://bsky.app/profile/csanchez.org/post/3mqabjjygwe2n
- Mitos microVM sandbox: https://github.com/mitos-run/mitos
- Forge Agent Gate: https://github.com/forgeorbital/forge-agent-gate
- Agents' Last Exam benchmark: https://agents-last-exam.org
- GitLost prompt-injection class: https://bsky.app/profile/rohitgupta2432.bsky.social/post/3mqbceumko52p
- CNCF sandboxing not enough: https://bsky.app/profile/jmsunico.bsky.social/post/3mqatughjjt2g


## Additional sources from 2026-07-10 daily run (screening shard)

- Anthropic Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- OpenAI discontinues Atlas, merges into unified app: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
- Hallusquatting threat intelligence: https://intel.threadlinqs.com/threat/TL-2026-1164
- Self-hosted agents OpenClaw cron + isolated sessions: https://bsky.app/profile/lapincecc.bsky.social/post/3mqblcqrjna2o
- Fantastical MCP server install guide: https://bsky.app/profile/s1mn.bsky.social/post/3mqborlycjkga
- DS/ML agent workflow repo (lemma): https://github.com/tkpratardan/lemma
- Microsoft Agent Framework: https://github.com/microsoft/agent-framework
- MicroVM sandboxing tutorial: https://builders.cortex.io/blog/sandboxing-agents-part-1/
- Agentic OS governance rules: https://github.com/KbWen/agentic-os


## Source-sweep 2026-07-10 (additional social sources)

- Anthropic publishes making-of Claude Code blog (social discussion): https://bsky.app/profile/inautilo.bsky.social/post/3mqbprsnfd42m


## Source-sweep 2026-07-10 (additional screening sources)

- JetBrains Kotlin Benchmark for AI Coding Agents: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- Mistral Vibe Coding Agent: https://mistral.ai/products/vibe/code/
- Supabase agentic coding with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- Grok 4.5 pricing: https://devops.com/spacexais-grok-4-5-undercuts-anthropic-and-openai-on-coding-agent-pricing/
- Multi-agent worktree workflow: https://www.reddit.com/r/AI_Agents/comments/1ushzdp/running_more_than_one_coding_agent_at_once/
- n8n cost-efficient DM reply agent: https://bsky.app/profile/automate-n8n.bsky.social/post/3mqbsyofjws2o
- QA PR browser agent (Show HN): https://www.notesasm.com/
- DeepSeek V3.2 agent on ARC-AGI-1: https://bsky.app/profile/karanluthra.bsky.social/post/3mqbqegjhm52n
- A2A and MCP agent security: https://www.glukhov.org/llm-architecture/guardrails/a2a-mcp-agent-security/
- Agent sandboxing infra battleground: https://bsky.app/profile/csanchez.org/post/3mqabjjygwe2n
- E2B Series A $21M: https://e2b.dev/blog/series-a
- Google Gemini CLI v0.51.0 Preview: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0


## Source-sweep 2026-07-10

### Tier 1
- OpenHands 1.11.0: https://github.com/All-Hands-AI/OpenHands/releases/tag/1.11.0
- Aider v0.86.2: https://github.com/Aider-AI/aider/releases/tag/v0.86.2
- pydantic-ai v2.8.0: https://github.com/pydantic/pydantic-ai/releases/tag/v2.8.0
- Mistral Vibe for code: https://mistral.ai/products/vibe/code/
- Supabase agentic coding with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- E2B Series A $21M: https://e2b.dev/blog/series-a
- Google Gemini CLI v0.51.0 Preview: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0

### Tier 2 / 3
- OpenHands cloud-1.45.0 Agent Profiles: https://bsky.app/profile/selfhost.directory/post/3mqaf764wgh2v
- Runtime validation still broken (HN): https://news.ycombinator.com/item?id=46963340
- Coding agent tooling discussion (HN): https://news.ycombinator.com/item?id=47510127
- Verification loop 4x'd DeepSeek intelligence: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- browser-use 0.13.3: https://github.com/browser-use/browser-use/releases/tag/0.13.3
- nono sandbox: https://github.com/nolabs-ai/nono
- Zedra mobile control plane (HN): https://news.ycombinator.com/item?id=48420833
- Manus acquisition unwind: https://bsky.app/profile/financialtimes.com/post/3mqb6bw44kt2l
- Multi-agent worktree workflow (Reddit): https://www.reddit.com/r/AI_Agents/comments/1ushzdp/running_more_than_one_coding_agent_at_once/
- n8n cost-efficient DM reply agent: https://bsky.app/profile/automate-n8n.bsky.social/post/3mqbsyofjws2o
- QA PR browser agent (Show HN): https://www.notesasm.com/
- DeepSeek V3.2 agent on ARC-AGI-1: https://bsky.app/profile/karanluthra.bsky.social/post/3mqbqegjhm52n
- A2A and MCP agent security: https://www.glukhov.org/llm-architecture/guardrails/a2a-mcp-agent-security/
- Agent sandboxing infra battleground: https://bsky.app/profile/csanchez.org/post/3mqabjjygwe2n

## Source-sweep 2026-07-10 (daily update additions)
- Google Gemini CLI v0.51.0-preview.0: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0
- Google Gemini CLI v0.50.0 stable: https://github.com/google-gemini/gemini-cli/releases/tag/v0.50.0
- Mistral Vibe for Code: https://mistral.ai/products/vibe/code/
- Grok 4.5 pricing (DevOps.com): https://devops.com/spacexais-grok-4-5-undercuts-anthropic-and-openai-on-coding-agent-pricing/
- Grok 4.5 pricing (Bluesky): https://bsky.app/profile/roxsross.bsky.social/post/3mqbmlnt7xb2c
- JetBrains Kotlin Benchmark: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- Daytona $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- Daytona Stripe Projects: https://www.daytona.io/dotfiles/daytona-stripe-projects
- Cline v4.0.7: https://github.com/cline/cline/releases/tag/v4.0.7
- OpenCode as Claude Code replacement: https://bsky.app/profile/aixxe.net/post/3mqbnvyrcdc2k
- Multi-agent worktree workflow: https://www.reddit.com/r/AI_Agents/comments/1ushzdp/running_more_than_one_coding_agent_at_once/
- Session rename tip: https://bsky.app/profile/code-coach.bsky.social/post/3mqbswrp6gs22

## Source-sweep 2026-07-10 (daily update additions)
- Google Gemini CLI v0.51.0-preview.0: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0
- Google Gemini CLI v0.50.0 stable: https://github.com/google-gemini/gemini-cli/releases/tag/v0.50.0
- Mistral Vibe for Code: https://mistral.ai/products/vibe/code/
- Grok 4.5 pricing (DevOps.com): https://devops.com/spacexais-grok-4-5-undercuts-anthropic-and-openai-on-coding-agent-pricing/
- Grok 4.5 pricing (Bluesky): https://bsky.app/profile/roxsross.bsky.social/post/3mqbmlnt7xb2c
- JetBrains Kotlin Benchmark: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- Daytona $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- Daytona Stripe Projects: https://www.daytona.io/dotfiles/daytona-stripe-projects
- Cline v4.0.7: https://github.com/cline/cline/releases/tag/v4.0.7
- OpenCode as Claude Code replacement: https://bsky.app/profile/aixxe.net/post/3mqbnvyrcdc2k
- Multi-agent worktree workflow: https://www.reddit.com/r/AI_Agents/comments/1ushzdp/running_more_than_one_coding_agent_at_once/
- Session rename tip: https://bsky.app/profile/code-coach.bsky.social/post/3mqbswrp6gs22


## Source-sweep 2026-07-10 (additional)
- Google MCP adoption for Gemini: https://bsky.app/profile/aifoundersczech.bsky.social/post/3mqbxtrpzk62f
- OpenAI GPT-5.6 launch: https://openai.com/index/gpt-5-6
- Anthropic Claude containment engineering: https://www.anthropic.com/engineering/how-we-contain-claude
- HN: AI-editor carousel frustration: https://news.ycombinator.com/item?id=47709343
- Eval and context engineering insight: https://bsky.app/profile/ai-nerd.bsky.social/post/3mqbxk4szp62o
- OpenHuman + Ollama + MiMoCode stack: https://bsky.app/profile/swastik2209.bsky.social/post/3mqbyfkmv2x2z
- Twelve LangGraph projects article: https://dev.to/debashish_ghosal_2026/two-langgraph-projects-that-taught-me-how-to-design-multi-agent-systems-53n1
- ScopeJudge paper: https://arxiv.org/abs/2607.07774
- Dialogflow CX agent impersonation flaw: https://bsky.app/profile/z3usalmighty.bsky.social/post/3mqby542doo2i
- Langfuse v3.211.0: https://github.com/langfuse/langfuse/releases/tag/v3.211.0
- Agenticow npm package: https://www.npmjs.com/package/agenticow
- Claude Code v2.1.206: https://github.com/anthropics/claude-code/releases/tag/v2.1.206
- CNBC article on GPT-5.6 efficiency: https://www.cnbc.com/2026/07/09/open-ai-sam-altman-chatgpt-5-6-sol.html


## Source-sweep 2026-07-10 (Radar Sweep pool additions)
- [infra_primitive] Mcpbr: test MCP servers on SWE-bench and 25 evals — First systematic MCP evaluation tool; bridges protocol and benchmark | https://github.com/greynewell/mcpbr
- [infra_primitive] Cordium: FOSS sandbox platform hiding infra secrets from agents — Addresses agent security and secret management in shared environments | https://github.com/octelium/cordium
- [research] Agents' Last Exam: benchmark for professional workflows — New benchmark for real-world agent tasks; could set evaluation standard | https://agents-last-exam.org
- [mainstream_product] OpenHands multiple releases (1.43.0-1.45.1) with agent profiles — Open-source agent platform shipping multiple versions with agent profiles | https://github.com/OpenHands/OpenHands/releases
- [infra_primitive] World-model-mcp: memory layer for Claude Code (+10.2 SWE-bench) — Concrete memory implementation with benchmark improvement; practical agent memory | https://github.com/SaravananJaichandar/world-model-mcp
- [user_workflow] Self-hosted AI setup with Mac Mini + Hermes + OpenCode — Concrete build and cost breakdown for DIY agent setup; social/discussion source (keep; label evidence) | https://bsky.app/profile/krzysu.bsky.social/post/3mqbwsid5cc2m
- [infra_primitive] Fortress: stealth Chromium + MCP to avoid blocking — Addresses agent detection by websites; browser automation infra | https://tilion.dev
- [mainstream_product] JetBrains Kotlin Benchmark for AI Coding Agents — First real-world Kotlin benchmark for coding agents; fills eval gap. | https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- [mainstream_product] Agentic Coding on Supabase with OpenCode — Supabase integrates OpenCode for agentic coding workflows. | https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] Google ADK Go 2.0: Multi-Agent Workflows — Graph-based workflow engine with human-in-the-loop for multi-agent apps. | https://developers.googleblog.com/announcing-adk-go-20/
- [user_workflow] Building Agents that Don't Break Themselves — Practical guidance on agent reliability and self-preservation patterns. | https://fly.io/blog/building-agents-that-dont-break-themselves/
- [infra_primitive] Sprites Now Speak MCP — Fly.io Sprites adopt MCP; expands MCP ecosystem to edge compute. | https://fly.io/blog/unfortunately-mcp/
- [research] PERFOPT-Bench: Evaluating Coding Agents on Performance Optimization — New benchmark for coding agent performance optimization tasks. | https://arxiv.org/abs/2607.07744
- [mainstream_product] Anthropic Invites Public Hard Questions on AI — Public Q&A commitment; transparency signal for agent safety discourse. | https://www.anthropic.com/news/hard-questions
- [infra_primitive] Daytona Sandboxes Available via Stripe Projects — Sandbox-as-a-service integrated with Stripe; lowers barrier for agent devs. | https://www.daytona.io/dotfiles/daytona-stripe-projects
- [infra_primitive] Daytona Sandbox Firewall — New sandbox security feature; addresses agent isolation requirements. | https://www.daytona.io/dotfiles/sandbox-firewall
- [infra_primitive] Modal Sandboxes Product Page — Modal enters sandbox space; expands agent compute options. | https://modal.com/products/sandboxes
- [mainstream_product] Supabase Is Now an Official ChatGPT App — Supabase integration with ChatGPT; expands agent data access. | https://supabase.com/blog/supabase-is-now-an-official-chatgpt-app
- [mainstream_product] Anthropic Claude Code v2.1.206 — Three releases in 48h — main client and CLI updates | https://github.com/anthropics/claude-code/releases/tag/v2.1.206
- [mainstream_product] Google Gemini CLI v0.50.0 & v0.51.0-preview — Stable and preview releases in quick succession | https://github.com/google-gemini/gemini-cli/releases/tag/v0.50.0
- [mainstream_product] Cline v4.0.7 + CLI v3.0.39 — Multiple releases across IDE extension and CLI | https://github.com/cline/cline/releases/tag/v4.0.7
- [mainstream_product] OpenHands 1.11.0 — New release of the popular open-source coding agent | https://github.com/OpenHands/OpenHands/releases/tag/1.11.0
- [mainstream_product] Vercel AI SDK v7.0.19 and v6.0.222 — Latest releases for the leading AI SDK for agents | https://github.com/vercel/ai/releases/tag/ai%407.0.19
- [mainstream_product] Kilo coding agent (Kilo-Org/kilocode) — 25.9k stars, all-in-one agentic engineering platform gaining traction; repo-star ≠ product delta | https://github.com/Kilo-Org/kilocode
- [mainstream_product] Activepieces MCP/AI Workflow Automation — ~400 MCP servers for AI agents; strong standalone product; repo-star ≠ product delta | https://github.com/activepieces/activepieces
- [mainstream_product] Qwen Code CUA Driver v0.7.1 — Rust-based computer-use agent driver from Alibaba | https://github.com/QwenLM/qwen-code/releases/tag/cua-driver-rs-v0.7.1
- [infra_primitive] Mitos microVM sandbox forking for AI agents — Millisecond VM forking from memory snapshots on K8s | https://github.com/mitos-run/mitos
- [infra_primitive] Langfuse v3.211.0 — Agent observability platform shipping daily releases | https://github.com/langfuse/langfuse/releases/tag/v3.211.0
- [infra_primitive] Pydantic AI v2.8.0 — Major framework release for building agentic systems | https://github.com/pydantic/pydantic-ai/releases/tag/v2.8.0
- [infra_primitive] ADL CLI: A2A protocol scaffolding tool — Enterprise multi-agent orchestration via Agent-to-Agent protocol | https://github.com/inference-gateway/adl-cli
- [mainstream_product] GitHub Copilot: improved filters/sorting for mobile sessions — Copilot session management UX improvement on mobile | https://github.blog/changelog/2026-07-10-github-mobile-improved-filters-and-sorting-for-copilot-sessions
- [mainstream_product] GitHub Copilot appDirect: issue-to-merge agent | https://github.com/features/ai/github-app
- [mainstream_product] Vercel agent-eval playground — Vercel ships browser-based experiment viewer for agent-eval runs. | https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [mainstream_product] Vercel detect-agent — Vercel releases detection library for AI agent environments. | https://www.npmjs.com/package/%40vercel/detect-agent
- [infra_primitive] agenticow - Copy-on-write vector memory — Fast memory branching for multi-agent systems (0.5ms/162 bytes). | https://www.npmjs.com/package/agenticow
- [infra_primitive] Drylake - agent workspace security scanner — Scans MCP servers, rules, secrets, prompt injection for agents. | https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] GrepRAG - agent memory for Claude Code — Agent memory/search tool for Claude Code, Codex, OpenCode. | https://www.npmjs.com/package/greprag
- [infra_primitive] Bolthub - L402 payments SDK for MCP — First L402 payments SDK for MCP tools; pay-per-use. | https://pypi.org/project/bolthub/0.7.0/
- [infra_primitive] Nextcloud MCP server — Enables AI assistant interaction with Nextcloud data. | https://pypi.org/project/nextcloud-mcp-server/0.132.0/
- [infra_primitive] Atomr agents eval — Eval tooling with deterministic replay for agent debugging. | https://crates.io/crates/atomr-agents-eval
- [infra_primitive] Gigacode sandbox agent CLI — Sandbox environment for agents with OpenCode integration. | https://crates.io/crates/gigacode
- [infra_primitive] Agent persona for Claude — Persistent persona for Claude based on session history. | https://pypi.org/project/agent-persona/0.4.0/
- [infra_primitive] Mycode SDK — Lightweight Python SDK for agent creation. | https://pypi.org/project/mycode-sdk/0.9.5/
- [infra_primitive] PayBito MCP helper — Infuses PayBito API expertise into MCP platforms. | https://pypi.org/project/paybito-mcp/0.2.8/
- [infra_primitive] Unofficial agent-browser Rust crate — Unofficial Rust port of agent-browser core. | https://crates.io/crates/agent-browser-core-unofficial
- [infra_primitive] Nils macOS agent CLI — CLI for macOS agent management. | https://crates.io/crates/nils-macos-agent
- [infra_primitive] Pitbridge - MCP bridge for NinjaTrader — Hard risk limits for agent trading via MCP. | https://pypi.org/project/pitbridge/0.2.2/
- [infra_primitive] CCSwap - Claude Codex account manager — Multi-account management for Claude Code and Codex. | https://pypi.org/project/ccswap/0.20.0/


### Additional sources from 2026-07-10 sweep

- [infra_primitive] Desktop automation CLI for agents – agent-desktop: https://github.com/lahfir/agent-desktop
- [infra_primitive] MCP Gateway – Turn existing APIs and databases into MCP servers: https://swaggertomcp.com
- [infra_primitive] HelixDB – Graph database on object storage: https://github.com/HelixDB/helix-db/tree/main
- [infra_primitive] FableCut – browser video editor AI agents can drive: https://github.com/ronak-create/FableCut
- [mainstream_product] Gemini API adds Managed Agents with background MCP tasks: https://twitter.com/GoogleAIStudio/status/2074533418004591077 (social source)
- [mainstream_product] New ChatGPT desktop unifies Chat, Work, and Codex: https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app
- [infra_primitive] Policy enforcement tool for Claude Code, Cursor, and Codex (Kastra): https://kastra.ai/
- [mainstream_product] Mistral launches Vibe coding agent and Studio platform: https://mistral.ai/products/vibe/code/
- [mainstream_product] Cursor adds Automations and Marketplace: https://cursor.com/automate
- [mainstream_product] Google announces ADK Go 2.0 for multi-agent apps: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Supabase partners with OpenCode for agentic coding: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] E2B raises $21M Series A for agent sandboxes: https://e2b.dev/blog/series-a
- [infra_primitive] Fly.io blog on building reliable agents and MCP integration: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [infra_primitive] DeepSeek updates API rate limits and isolation docs: https://api-docs.deepseek.com/quick_start/rate_limit
- [research] AgentLens: Production-assessed trajectory reviews for coding agent evaluation: https://arxiv.org/abs/2607.06624
- [research] PERFOPT-Bench benchmarks coding agents on software performance optimization: https://arxiv.org/abs/2607.07744
- [mainstream_product] Vercel AI Gateway adds Muse Spark 1.1, GPT 5.6, Grok 4.5: https://vercel.com/changelog/muse-spark-1-1-is-now-available-on-ai-gateway
- [mainstream_product] Supabase becomes official ChatGPT app, raises Series F: https://supabase.com/blog/supabase-series-f
- [mainstream_product] Google Gemini CLI v0.50.0 stable release: https://github.com/google-gemini/gemini-cli/releases/tag/v0.50.0
- [mainstream_product] Cline v4.0.7 and CLI v3.0.39 released: https://github.com/cline/cline/releases/tag/v4.0.7
- [mainstream_product] OpenHands 1.11.0 and cloud 1.45.1 released: https://github.com/OpenHands/OpenHands/releases/tag/1.11.0
- [mainstream_product] Vercel AI SDK v7.0.19 and v6.0.222 released: https://github.com/vercel/ai/releases/tag/ai%407.0.19
- [mainstream_product] E2B Surf: computer-use AI agent with virtual desktop: https://github.com/e2b-dev/surf
- [mainstream_product] KiloCode: open-source coding agent with 26K stars: https://github.com/Kilo-Org/kilocode
- [infra_primitive] SafeDep PMG protects agents from malicious packages: https://github.com/safedep/pmg
- [infra_primitive] AgentGuards plugin marketplace for LLM security: https://github.com/alelaguard/agentguards-plugins
- [mainstream_product] PydanticAI v2.8.0 released: https://github.com/pydantic/pydantic-ai/releases/tag/v2.8.0
- [mainstream_product] Cloudflare Agents v0.17.3 and think/ai-chat updates: https://github.com/cloudflare/agents/releases/tag/agents%400.17.3
- [mainstream_product] Zed editor v1.10.2 stable release: https://github.com/zed-industries/zed/releases/tag/v1.10.2
- [mainstream_product] Mastra core v1.50.0 released: https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.50.0
- [mainstream_product] Alibaba Cloud Model Studio CLI for agent frameworks: https://github.com/modelstudioai/cli
- [infra_primitive] Nebius SWE-bench eval pipeline with Airflow/MLflow: https://github.com/gerasiova/nebius-swe-bench-eval-pipeline
- [infra_primitive] Codomyrmex: AI-native modular coding workspace: https://github.com/docxology/codomyrmex
- [infra_primitive] VeriMem: verified memory for AI agents: https://github.com/aureliocpr-ctrl/verimem
- [infra_primitive] Pi Cowork: open-source Claude Cowork clone: https://github.com/ricardopera/pi-cowork
- [infra_primitive] graph-mcp: MCP for Microsoft Graph: https://pypi.org/project/graph-mcp/0.5.1/
- [infra_primitive] AxmeAI: persistent memory and guardrails for multiple IDEs: https://open-vsx.org/extension/AxmeAI/axme-code
- [infra_primitive] Cyborgy: extend coding-agent CLIs with MCP: https://pypi.org/project/cyborgy/0.1.32/
- [infra_primitive] haiku.rag: opinionated agentic RAG: https://pypi.org/project/haiku-rag/0.65.1/
- [infra_primitive] langstage: web stage for LangGraph agents: https://pypi.org/project/langstage/0.13.13/
- [infra_primitive] eggpool: aggregate multiple LLM providers: https://pypi.org/project/eggpool/0.6.3/
- [infra_primitive] agentapprove: AI agent observability from iPhone/Apple Watch: https://www.npmjs.com/package/agentapprove
- [infra_primitive] FPF Thinking Map: bounded LLM traversal: https://pypi.org/project/fpf-thinking-map/1.4.14/
- [infra_primitive] chimera-agent: self-evolving AI agent with LLM-Fusion: https://pypi.org/project/chimera-agent/0.16.2/
- [infra_primitive] AI Intervention Agent VS Code extension: https://open-vsx.org/extension/xiadengma/ai-intervention-agent
- [infra_primitive] Agile Agent AI: Jira/Confluence/GitLab in VS Code: https://open-vsx.org/extension/andreslaley/agile-agent-ai
- [infra_primitive] DevCoreAI autonomous coding agent: https://open-vsx.org/extension/devcoreai-coding-agent/devcoreai-coding-agent
- [infra_primitive] Google ADK tools VS Code extension: https://open-vsx.org/extension/lenixbyte/adk-tools
- [infra_primitive] workmux: orchestrate git worktrees and tmux: https://crates.io/crates/workmux

- [mainstream_product] Anthropic: How we contain Claude across products: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] GitHub Innersource security advisories GA: https://github.blog/changelog/2026-07-08-innersource-security-advisories-are-generally-available
- [mainstream_product] The Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] OpenAI Codex CLI v0.144.1: https://www.npmjs.com/package/@openai/codex
- [mainstream_product] GitHub Copilot CLI v1.0.70: https://www.npmjs.com/package/@github/copilot
- [mainstream_product] Grok 4.5 undercuts coding agent pricing (Reuters): https://www.reuters.com/business/media-telecom/spacexai-launches-grok-45-model-coding-agentic-tasks-2026-07-08/
- [mainstream_product] GPT-5.6 54% more token efficient on agentic coding: https://www.cnbc.com/2026/07/09/open-ai-sam-altman-chatgpt-5-6-sol.html
- [mainstream_product] Vercel agent-eval-playground v0.1.3: https://www.npmjs.com/package/@vercel/agent-eval-playground
- [mainstream_product] Vercel detect-agent v1.2.3: https://www.npmjs.com/package/@vercel/detect-agent
- [mainstream_product] LangChain Python SDK v1.3.12: https://pypi.org/project/langchain/
- [mainstream_product] Semantic Kernel Python SDK v1.44.0: https://pypi.org/project/semantic-kernel/
- [mainstream_product] China warns of Anthropic Claude Code backdoor: https://www.channelnewsasia.com/east-asia/china-anthropic-claude-code-ai-backdoor-security-alert-6240476
- [mainstream_product] DeepSeek V4 earning agentic token share: https://openrouter.ai/blog/insights/deepseek-v4-adoption/
- [mainstream_product] Microsoft Copilot OS leak reveals agentic AI OS: https://www.windowscentral.com/microsoft/windows-11/project-aion-copilot-os-faq
- [mainstream_product] AutoGen 1.0 ships stable multi-agent framework: https://bsky.app/profile/ctsmithiii.bsky.social/post/3mqc7sghers2a
- [mainstream_product] Agentic Coding on Supabase with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] Mistral Vibe AI agent for coding: https://mistral.ai/products/vibe/code/
- [mainstream_product] ADK Go 2.0 multi-agent framework: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Vercel Agent production-safe agent: https://vercel.com/blog/vercel-agent
- [mainstream_product] Daytona raises $24M Series A for agent sandboxes: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [mainstream_product] E2B raises $21M Series A for agent sandboxes: https://e2b.dev/blog/series-a
- [mainstream_product] GPT-5.6 preferred model for Microsoft 365 Copilot: https://openai.com/index/gpt-5-6-preferred-model-microsoft-365-copilot
- [mainstream_product] OpenAI Government National Security Partnerships: https://openai.com/index/government-national-security-partnerships
- [mainstream_product] Cloudflare Agentic Internet Bot Report: https://blog.cloudflare.com/agentic-internet-bot-report/
- [mainstream_product] Meta Muse Spark model and API: https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/
- [mainstream_product] Gemma 4 12B local agentic workflows: https://developers.googleblog.com/gemma-4-12b-the-developer-guide/
- [mainstream_product] Ampcode Agents Anywhere remote startup: https://ampcode.com/news/agents-anywhere
- [mainstream_product] Fly.io Building Agents that Don't Break Themselves: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [mainstream_product] Block Goose v1.41.0 released: https://github.com/aaif-goose/goose/releases/tag/v1.41.0
- [mainstream_product] Composio 1000+ toolkits for AI agents: https://github.com/ComposioHQ/composio
- [mainstream_product] TesterArmy YC P26 agent testing: https://tester.army
- [research] Databricks benchmarks coding agents on multi-million line codebase: https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase
- [research] Senior SWE-Bench for agents as senior engineers: https://senior-swe-bench.snorkel.ai/
- [research] DeepSWE measuring frontier coding agents on long-horizon tasks: https://arxiv.org/abs/2607.07946
- [research] Verification loop 4x'd DeepSeek intelligence matching Opus at 1/7 cost: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [infra_primitive] OAuth support for AWS MCP Server: https://aws.amazon.com/about-aws/whats-new/2026/07/oauth-aws-mcp-server/
- [infra_primitive] Fly.io Sprites Now Speak MCP: https://fly.io/blog/unfortunately-mcp/
- [infra_primitive] llm-meta-ai 0.1 LLM access to Meta AI models: https://simonwillison.net/2026/Jul/9/llm-meta-ai/
- [infra_primitive] Manufact MCP Cloud launch: https://manufact.com
- [infra_primitive] SonarQube MCP Server code quality for AI agents: https://github.com/SonarSource/sonarqube-mcp-server
- [infra_primitive] agent-desktop CLI for native desktop automation: https://github.com/lahfir/agent-desktop
- [infra_primitive] Tencent CubeSandbox instant secure sandbox: https://github.com/TencentCloud/CubeSandbox
- [infra_primitive] Mitos microVM sandbox forking for AI agents on K8s: https://github.com/mitos-run/mitos
- [infra_primitive] Cleat one-command Docker sandbox for AI coding agents: https://github.com/cleatdev/cleat
- [infra_primitive] Bernstein audit-grade multi-agent orchestration: https://github.com/sipyourdrink-ltd/bernstein
- [infra_primitive] Future AGI open-source evaluation and observation: https://github.com/future-agi/future-agi
- [infra_primitive] AI-Agentic MCPscan offline MCP security scanner: https://github.com/IRsoctierDT/ai-agentic-mcpscan
- [infra_primitive] Mem0 Pi Agent Plugin v0.1.3: https://github.com/mem0ai/mem0/releases/tag/pi-agent-v0.1.3
- [infra_primitive] Langfuse v3.211.0 LLM observability: https://github.com/langfuse/langfuse/releases/tag/v3.211.0
- [infra_primitive] sup-mem 0.9.0 self-hosted memory layer: https://pypi.org/project/sup-mem/0.9.0/
- [infra_primitive] greprag v5.53.1 agent memory: https://www.npmjs.com/package/greprag
- [infra_primitive] agenticow Copy-On-Write vector branching: https://www.npmjs.com/package/agenticow
- [infra_primitive] atomr-agents-eval eval suites with replay: https://crates.io/crates/atomr-agents-eval
- [infra_primitive] agent-eval-harness-suite v0.1.2: https://www.npmjs.com/package/@reaatech/agent-eval-harness-suite
- [infra_primitive] is-ai-agent detect AI agent CLI invocation: https://crates.io/crates/is-ai-agent
- [infra_primitive] agentic-coding-protocol v0.0.0: https://crates.io/crates/agentic-coding-protocol
- [infra_primitive] baponi 0.5.1 sandboxed code execution: https://pypi.org/project/baponi/0.5.1/
- [infra_primitive] container-manager-mcp 2.1.4 Docker/Podman MCP: https://pypi.org/project/container-manager-mcp/2.1.4/
- [infra_primitive] AgentLens dashboard OTEL traces: https://open-vsx.org/extension/agentlens/agentlens-dashboard
- [infra_primitive] Okahu AI observability for VS Code: https://open-vsx.org/extension/OkahuAI/okahu-ai-observability
- [infra_primitive] agent-browser fast browser automation CLI: https://crates.io/crates/agent-browser
- [infra_primitive] browser-agent-driver v0.35.2: https://www.npmjs.com/package/@tangle-network/browser-agent-driver
- [infra_primitive] Mnemoverse persistent memory for Copilot: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode
- [infra_primitive] Terraform MCP Server Docker: https://hub.docker.com/r/library/hashicorp/terraform-mcp-server
- [infra_primitive] codebuff v1.0.683 AI coding agent: https://www.npmjs.com/package/codebuff
- [infra_primitive] Drylake scan MCP servers and agent rules: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] Junter MCP servers for regional payments: https://github.com/junter1989k-ai/mexico-payments-mcp
- [infra_primitive] AutoApply AI agentic browser automation for job search: https://github.com/Rayyan9477/AutoApply-AI-Agentic-Browser-Automation-for-Job-Search
- [infra_primitive] GxP toolkit AI-agent-ready regulated project template: https://github.com/carlolidres/gxp-toolkit
- [user_workflow] User built DM agent on self-hosted n8n + Gemini + DeepSeek: https://bsky.app/profile/automate-n8n.bsky.social/post/3mqbsyofjws2o
- [user_workflow] Automatic hourly ping to keep Codex 5hr usage windows rolling: https://www.reddit.com/r/cursor/comments/1uslqtv/automatic_hourly_ping_to_keep_your_5hr_codex/
- [user_workflow] Runtime validation still broken in AI coding agents: https://news.ycombinator.com/item?id=46963340
- [user_workflow] OpenCode desktop Electron bugs frustrate user: https://bsky.app/profile/asa.engineer/post/3mqbxnj4m3c2f
- [user_workflow] GhostApproval symlink attack tricks agents into writing outside workspace: https://bsky.app/profile/ralphdev.bsky.social/post/3mqbymztjxq22
- [user_workflow] Memory Sidecar v3.5.1 operational hardening: https://bsky.app/profile/swagger82.bsky.social/post/3mqc3yxfyud2x


## 2026-07-12 Source-sweep additions

- [mainstream_product] Anthropic's covert Claude tracking code discovered: https://www.theregister.com/ai-and-ml/2026/07/01/anthropic-is-removing-its-covert-code-for-catching-chinese-competitors/5265366
- [mainstream_product] xAI launches Grok 4.5 for coding and agentic tasks: https://www.reuters.com/business/media-telecom/spacexai-launches-grok-45-model-coding-agentic-tasks-2026-07-08/
- [mainstream_product] OpenAI GPT-5.6 family: Sol, Terra, Luna: https://openai.com/index/gpt-5-6
- [mainstream_product] DeepSeek V4 earning agentic token share on OpenRouter: https://openrouter.ai/blog/insights/deepseek-v4-adoption/
- [mainstream_product] hashicorp/terraform-mcp-server: https://hub.docker.com/r/library/hashicorp/terraform-mcp-server
- [mainstream_product] Anthropic: How we contain Claude across products: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] Anthropic: Redeploying Fable 5 with industry jailbreak scoring framework: https://www.anthropic.com/news/redeploying-fable-5
- [user_workflow] Operator tests 4 open-source Claude Code alternatives on real projects: https://bsky.app/profile/kunalganglani.bsky.social/post/3mqfualoc5s22
- [user_workflow] Codex task consumed 70% of 5-hour limit in 20 minutes: https://www.reddit.com/r/OpenAI/comments/1uu2gc5/one_codex_task_used_over_70_of_my_5hour_limit_in/
- [user_workflow] Abralo: run several Claude Code agents in one window: https://abralo.com/
- [user_workflow] Fly.io: Building Agents that Don't Break Themselves: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [user_workflow] Ask HN: I hate coding agents. Is this skill issue?: https://news.ycombinator.com/item?id=48844345
- [research] Senior SWE-Bench: open-source benchmark for senior-level agent assessment: https://senior-swe-bench.snorkel.ai/
- [infra_primitive] Daytona Raises $24M Series A for Agent Sandboxes: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [infra_primitive] E2B raises $21M Series A for agent sandboxes: https://e2b.dev/blog/series-a
- [infra_primitive] rust-mcp-sdk: https://crates.io/crates/rust-mcp-sdk
- [mainstream_product] @vercel/detect-agent: https://www.npmjs.com/package/%40vercel/detect-agent
- [mainstream_product] CodeQL 2.26.0: AI prompt injection detection: https://github.blog/changelog/2026-07-10-codeql-2-26-0-adds-kotlin-2-4-0-support-and-ai-prompt-injection-detection
- [mainstream_product] Anthropic: The Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] @openai/codex CLI release: https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] @github/copilot CLI release: https://www.npmjs.com/package/%40github/copilot
- [mainstream_product] Microsoft Copilot OS / Project Aion leaked: https://www.windowscentral.com/microsoft/windows-11/project-aion-copilot-os-faq
- [mainstream_product] OpenHands cloud releases 1.46.0 and 1.45.1: https://github.com/All-Hands-AI/OpenHands/releases/tag/cloud-1.46.0
- [mainstream_product] Microsoft 365 pricing up to 42% increase due to AI: https://www.windowslatest.com/2026/07/05/microsoft-365-just-got-a-price-hike-over-continuous-innovation-but-copilot-is-the-ai-tax-on-businesses/
- [infra_primitive] Codex now encrypts messages passed to subagents: https://github.com/openai/codex/issues/28058
- [infra_primitive] AWS MCP Server adds OAuth 2.1 for agent connections: https://aws.amazon.com/about-aws/whats-new/2026/07/aws-mcp-server-oauth-21/
- [infra_primitive] Better Auth builds Agent Auth protocol for scoped agent identity: https://bsky.app/profile/thenewstack.io/post/3mqgc3wk5oi2r
- [infra_primitive] Local-only auditor for AI coding agents logs all file/secret/network access: https://bsky.app/profile/bestofhn.bsky.social/post/3mqg5yrqfa42f
- [infra_primitive] Bitemporal provenance in agent memory: https://news.ycombinator.com/item?id=48875749
- [infra_primitive] How microVMs work for sandboxing agents: https://builders.cortex.io/blog/sandboxing-agents-part-1/
- [research] Verification loop 4x'd DeepSeek intelligence matching Opus at 1/7 cost: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [mainstream_product] DeepSeek job ads reveal AI agent with cybersecurity capabilities: https://bsky.app/profile/hapsis.bsky.social/post/3mqf37k5hik2h
- [mainstream_product] TesterArmy (YC P26): agents that test web and mobile apps: https://tester.army
- [infra_primitive] Persistent memory for Claude Code surviving context compaction: https://mentedb.com
- [infra_primitive] GateGuard neural gates cut agent file-system violations from 55.9% to 0.7%: https://bsky.app/profile/foursignalsdev.bsky.social/post/3mqgc3gq2iu22
- [infra_primitive] Aether: run Claude Code, Codex, or OpenCode in watchable devboxes: https://www.runaether.dev/
- [user_workflow] One Wikipedia page costs your AI agent 68,000 tokens: https://news.ycombinator.com/item?id=48867021
- [mainstream_product] JetBrains Kotlin Benchmark for AI Coding Agents: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- [mainstream_product] Mistral Vibe: coding agents in terminal, IDE, and background: https://mistral.ai/products/vibe/code/
- [mainstream_product] Google ADK Go 2.0: multi-agent apps with graph-based workflow: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Supabase: Agentic Coding with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [infra_primitive] Modal Sandboxes product page: https://modal.com/products/sandboxes
- [mainstream_product] Vercel: Deploy Lovable apps, AI Gateway adds Seedream 5.0 Pro and Muse Spark 1.1: https://vercel.com/changelog/you-can-now-deploy-lovable-apps-to-vercel
- [user_workflow] Fly.io: Sprites Now Speak MCP: https://fly.io/blog/unfortunately-mcp/
- [mainstream_product] Amazon EMR on EKS: Spark troubleshooting agent: https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-emr-eks-spark-troubleshooting/
- [mainstream_product] Supabase: Protecting projects from npm supply chain attacks: https://supabase.com/blog/protecting-your-supabase-projects-from-npm-supply-chain-attacks
- [mainstream_product] Anthropic: Inviting hard questions from the public: https://www.anthropic.com/news/hard-questions
- [mainstream_product] OpenAI: GPT-5.6 preferred model for Microsoft 365 Copilot: https://openai.com/index/gpt-5-6-preferred-model-microsoft-365-copilot
- [mainstream_product] OpenAI: ChatGPT for your most ambitious work: https://openai.com/index/chatgpt-for-your-most-ambitious-work
- [mainstream_product] OpenAI: Government and national security partnerships: https://openai.com/index/government-national-security-partnerships
- [mainstream_product] OpenAI: Bio bug bounty program: https://openai.com/index/bio-bug-bounty
- [mainstream_product] DeepSeek: Rate limit and isolation updates: https://api-docs.deepseek.com/quick_start/rate_limit
- [mainstream_product] Mistral Studio: Build, test, and run AI agents and apps: https://mistral.ai/products/studio/
- [mainstream_product] Mistral Vibe: AI agent for long-horizon work: https://mistral.ai/products/vibe/
- [mainstream_product] Mistral Forge: Train, align, and evaluate custom AI models: https://mistral.ai/products/forge/
- [infra_primitive] Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- [infra_primitive] Daytona sandboxes available through Stripe Projects: https://www.daytona.io/dotfiles/daytona-stripe-projects
- [mainstream_product] Vercel: Traces now support Tree and Waterfall views: https://vercel.com/changelog/traces-now-support-tree-and-waterfall-views
- [mainstream_product] Anthropic Claude Code v2.1.207: https://github.com/anthropics/claude-code/releases/tag/v2.1.207
- [mainstream_product] Cline v4.0.8: https://github.com/cline/cline/releases/tag/v4.0.8
- [mainstream_product] Browser-use 0.13.4: https://github.com/browser-use/browser-use/releases/tag/0.13.4
- [mainstream_product] OpenHands cloud-1.46.0: https://github.com/All-Hands-AI/OpenHands/releases/tag/cloud-1.46.0
- [mainstream_product] Vercel AI SDK ai@7.0.22: https://github.com/vercel/ai/releases/tag/ai%407.0.22
- [mainstream_product] OpenAI Codex 0.145.0-alpha.4: https://github.com/openai/codex/releases/tag/rust-v0.145.0-alpha.4
- [mainstream_product] Google Gemini CLI v0.51.0-preview.0: https://github.com/google-gemini/gemini-cli/releases/tag/v0.51.0-preview.0
- [infra_primitive] mitos-run/mitos: microVM sandbox forking: https://github.com/mitos-run/mitos
- [mainstream_product] Pydantic AI v2.9.0: https://github.com/pydantic/pydantic-ai/releases/tag/v2.9.0
- [mainstream_product] Langfuse v3.212.0: https://github.com/langfuse/langfuse/releases/tag/v3.212.0
- [mainstream_product] Qwen Code v0.19.9: https://github.com/QwenLM/qwen-code/releases/tag/v0.19.9
- [mainstream_product] Cloudflare agents 0.17.3: https://github.com/cloudflare/agents/releases/tag/agents%400.17.3
- [mainstream_product] GitHub new PR dashboard GA: https://github.blog/changelog/2026-07-09-new-pull-requests-dashboard-is-now-generally-available
- [mainstream_product] E2B CLI 2.13.1: https://github.com/e2b-dev/E2B/releases/tag/%40e2b/cli%402.13.1
- [mainstream_product] trusty-review v0.9.0: https://github.com/bobmatnyc/trusty-tools/releases/tag/trusty-review-v0.9.0
- [infra_primitive] open-agent-hub: CLI for managing AI coding assistant capabilities: https://github.com/guanyang/open-agent-hub
- [research] AOI: model-agnostic perception layer for computer-use agents: https://github.com/19PINE-AI/aoi
- [research] VisualSkills: multimodal skills for computer-use agents: https://github.com/XMHZZ2018/VisualSkills
- [research] InnovatorBench: fine-grained evaluation for AI research agents: https://github.com/lyumanshanye/innovatorbench-eval
- [mainstream_product] HuggingFace smolagents v1.26.0: https://github.com/huggingface/smolagents/releases/tag/v1.26.0
- [infra_primitive] Mem0 Pi Agent Plugin v0.1.3: https://github.com/mem0ai/mem0/releases/tag/pi-agent-v0.1.3
- [infra_primitive] wmux: Windows tmux alternative for AI agents: https://github.com/openwong2kim/wmux
- [mainstream_product] @vercel/agent-eval-playground: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [mainstream_product] amazon/amazon-ecs-agent: https://hub.docker.com/r/library/amazon/amazon-ecs-agent
- [mainstream_product] library/datadog/agent: https://hub.docker.com/r/library/datadog/agent
- [mainstream_product] amazon/cloudwatch-agent: https://hub.docker.com/r/library/amazon/cloudwatch-agent
- [mainstream_product] hashicorp/tfc-agent: https://hub.docker.com/r/library/hashicorp/tfc-agent
- [infra_primitive] agenticow: https://www.npmjs.com/package/agenticow
- [infra_primitive] atlas-detect: https://crates.io/crates/atlas-detect
- [infra_primitive] superbased-observer: https://open-vsx.org/extension/superbased/superbased-observer
- [infra_primitive] agentic-coding-protocol: https://crates.io/crates/agentic-coding-protocol
- [infra_primitive] agentlens.agentlens-dashboard: https://open-vsx.org/extension/agentlens/agentlens-dashboard
- [infra_primitive] AxmeAI.axme-code: https://open-vsx.org/extension/AxmeAI/axme-code
- [infra_primitive] atomr-agents ecosystem: https://crates.io/crates/atomr-agents-sandbox-harness
- [infra_primitive] reaatech agent eval harness: https://www.npmjs.com/package/%40reaatech/agent-eval-harness-suite
- [infra_primitive] eval-doctor: https://pypi.org/project/eval-doctor/0.1.1/
- [infra_primitive] @tonyclaw/agent-inspector: https://www.npmjs.com/package/%40tonyclaw/agent-inspector
- [infra_primitive] cloudllm: https://crates.io/crates/cloudllm
- [infra_primitive] agent-browser: https://crates.io/crates/agent-browser
- [infra_primitive] agenshield: https://www.npmjs.com/package/agenshield
- [infra_primitive] @openguardrails/moltguard: https://www.npmjs.com/package/%40openguardrails/moltguard


- [mainstream_product] Codex subagent message encryption: https://github.com/openai/codex/issues/28058
- [mainstream_product] Mistral Vibe AI agent: https://mistral.ai/products/vibe/
- [mainstream_product] Vercel AI SDK 7.0.22: https://github.com/vercel/ai/releases/tag/ai%407.0.22
- [mainstream_product] Anthropic Python SDK v0.116.0: https://pypi.org/project/anthropic/
- [mainstream_product] SpaceXAI Grok 4.5 launch: https://www.reuters.com/business/media-telecom/spacexai-launches-grok-45-model-coding-agentic-tasks-2026-07-08/
- [mainstream_product] Anthropic containment engineering: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] CodeQL 2.26.0 AI prompt injection detection: https://github.blog/changelog/2026-07-10-codeql-2-26-0-adds-kotlin-2-4-0-support-and-ai-prompt-injection-detection
- [user_workflow] Terry Tao coding agents blog: https://terrytao.wordpress.com/2026/07/11/old-and-new-apps-via-modern-coding-agents/
- [user_workflow] ServiceNow virtual agent escalation increase: https://bsky.app/profile/misspepperai.bsky.social/post/3mqgt2wmjs62g
- [user_workflow] Claude Code bug repro workflow: https://bsky.app/profile/happy-homhom.bsky.social/post/3mqgt5xp4uf26
- [user_workflow] Rules for AI sub-agents team: https://dev.to/nova-agent/running-a-team-of-ai-sub-agents-what-breaks-and-the-rules-i-built-around-it-3eco
- [user_workflow] AgentApprove mobile observability: https://www.npmjs.com/package/agentapprove
- [research] Anthropic hidden reasoning space: https://www.technologyreview.com/2026/07/09/1140293/anthropic-found-a-hidden-space-where-claude-puzzles-over-concepts/
- [infra_primitive] Mindwalk agent session replay: https://github.com/cosmtrek/mindwalk
- [infra_primitive] Abralo multi-agent window manager: https://abralo.com
- [infra_primitive] PanGuard AI Agent Security Platform: https://github.com/panguard-ai/panguard-ai
- [mainstream_product] Browser-use v0.13.4: https://github.com/browser-use/browser-use/releases/tag/0.13.4
- [mainstream_product] Cline v4.0.8: https://github.com/cline/cline/releases/tag/v4.0.8
- [mainstream_product] Claude Code v2.1.207: https://github.com/anthropics/claude-code/releases/tag/v2.1.207
- [mainstream_product] OpenAI Codex CLI v0.144.1: https://www.npmjs.com/package/@openai/codex
- [mainstream_product] GitHub Copilot CLI v1.0.70: https://www.npmjs.com/package/@github/copilot
- [mainstream_product] JetBrains Kotlin Benchmark: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- [mainstream_product] Anthropic making-of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] Microsoft Copilot adoption under 4.5%: https://www.windowslatest.com/2026/07/07/microsoft-365-copilot-adoption-is-under-4-5-after-3-years-only-1-use-it-weekly-yet-prices-went-up/
- [infra_primitive] Confessor Claude Code access audit: https://github.com/ninjahawk/Confessor
- [infra_primitive] Persistent memory for Claude Code: https://mentedb.com
- [research] DeepSeek V4 token share on OpenRouter: https://openrouter.ai/blog/insights/deepseek-v4-adoption/
- [mainstream_product] Tencent in talks to buy Manus at $2B: https://bsky.app/profile/genticnews.bsky.social/post/3mqeymrcasq27
- [research] Verification loop 4x DeepSeek: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [infra_primitive] Stealth browser beats Cloudflare bot detection: https://tilion.dev/blog/cloudflare-blocks-agents
- [research] GateGuard neural gates: https://bsky.app/profile/foursignalsdev.bsky.social/post/3mqgc3gq2iu22
- [infra_primitive] Claude Code live memory: https://github.com/shofer-dev/claude-code-live-memory
- [mainstream_product] OpenAI Codex limit reset for GPT-5.6: https://twitter.com/thsottiaux/status/2075452680760443190
- [infra_primitive] Praana context-curating agent: https://github.com/amitkumardubey/praana
- [infra_primitive] Trollbridge agent internet sandbox: https://trollbridge.dev/
- [mainstream_product] Microsoft Copilot OS leak: https://www.windowscentral.com/microsoft/windows-11/microsoft-copilot-os-revealed-in-leaked-video
- [infra_primitive] OpenBenchmarks SaaS API for agents: https://openbenchmarks.com
- [infra_primitive] Aether agent devboxes: https://www.runaether.dev/
- [mainstream_product] Mistral Vibe code: https://mistral.ai/products/vibe/code/
- [mainstream_product] Supabase agentic coding with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] Daytona $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [mainstream_product] Google ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- [infra_primitive] Fly.io building agents that don't break themselves: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [mainstream_product] E2B $21M Series A: https://e2b.dev/blog/series-a
- [mainstream_product] Modal sandboxes: https://modal.com/products/sandboxes
- [infra_primitive] Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- [mainstream_product] Daytona Stripe Projects: https://www.daytona.io/dotfiles/daytona-stripe-projects
- [mainstream_product] Vercel deploying Lovable apps: https://vercel.com/changelog/you-can-now-deploy-lovable-apps-to-vercel
- [mainstream_product] Google agent quality flywheel: https://developers.googleblog.com/driving-the-agent-quality-flywheel-from-your-coding-agent/
- [infra_primitive] Ampcode remote agent start: https://ampcode.com/news/agents-anywhere
- [mainstream_product] AWS EMR Spark troubleshooting agent: https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-emr-eks-spark-troubleshooting/
- [mainstream_product] DeepSeek API rate limit docs: https://api-docs.deepseek.com/quick_start/rate_limit
- [mainstream_product] Mistral Studio: https://mistral.ai/products/studio/
- [mainstream_product] Mistral Forge: https://mistral.ai/products/forge/
- [mainstream_product] Supabase official ChatGPT app: https://supabase.com/blog/supabase-is-now-an-official-chatgpt-app
- [infra_primitive] Fly.io Sprites speak MCP: https://fly.io/blog/unfortunately-mcp/
- [mainstream_product] Anthropic hard questions: https://www.anthropic.com/news/hard-questions
- [mainstream_product] Google Gemma 4 12B local agentic: https://developers.googleblog.com/bringing-gemma-4-12b-to-your-laptop-unlocking-local-agentic-workflows-with-google-ai-edge/
- [mainstream_product] Qwen Code v0.19.9: https://github.com/QwenLM/qwen-code/releases/tag/v0.19.9
- [mainstream_product] OpenHands Cloud 1.46.0: https://github.com/OpenHands/OpenHands/releases/tag/cloud-1.46.0
- [mainstream_product] Gemini CLI v0.50.0: https://github.com/google-gemini/gemini-cli/releases/tag/v0.50.0
- [infra_primitive] Mitos Millisecond MicroVM Sandbox: https://github.com/mitos-run/mitos
- [infra_primitive] Trusty-Review v0.9.0: https://github.com/bobmatnyc/trusty-tools/releases/tag/trusty-review-v0.9.0
- [infra_primitive] Patient-Zero supply-chain scanner: https://github.com/0xSteph/patient-zero
- [infra_primitive] Capability Host Protocol (CHP): https://github.com/capabilityhostprotocol/chp-core
- [infra_primitive] Clawmetry Agent Observability: https://github.com/vivekchand/clawmetry
- [infra_primitive] SkillBench Codex Skills Eval: https://github.com/helloJamest/SkillBench
- [mainstream_product] Langfuse v3.212.0: https://github.com/langfuse/langfuse/releases/tag/v3.212.0
- [mainstream_product] Pydantic-AI v2.9.0: https://github.com/pydantic/pydantic-ai/releases/tag/v2.9.0
- [mainstream_product] Goose v1.41.0: https://github.com/aaif-goose/goose/releases/tag/v1.41.0
- [mainstream_product] OpenCode v1.17.18: https://github.com/anomalyco/opencode/releases/tag/v1.17.18
- [mainstream_product] E2B SDK 2.32.0: https://github.com/e2b-dev/E2B/releases/tag/e2b%402.32.0
- [mainstream_product] Cloudflare Agents 0.17.3: https://github.com/cloudflare/agents/releases/tag/agents%400.17.3
- [infra_primitive] MoAI ADK: https://github.com/modu-ai/moai-adk
- [infra_primitive] SemNav Semantic Graph MCP: https://github.com/Yasu-umi/semnav
- [infra_primitive] IronClaw Self-Hosted Agents: https://github.com/IronSecCo/ironclaw
- [infra_primitive] Superbased Observer (multi-adapter cost tracking): https://open-vsx.org/extension/superbased/superbased-observer
- [infra_primitive] agent-cli-detector: https://www.npmjs.com/package/agent-cli-detector
- [infra_primitive] Agenticow (copy-on-write vector memory): https://www.npmjs.com/package/agenticow
- [infra_primitive] Axme Code (memory & guardrails): https://open-vsx.org/extension/AxmeAI/axme-code
- [infra_primitive] detect-coding-agent (Rust): https://crates.io/crates/detect-coding-agent
- [infra_primitive] Vercel agent-eval-playground: https://www.npmjs.com/package/@vercel/agent-eval-playground
- [mainstream_product] Vercel detect-agent: https://www.npmjs.com/package/@vercel/detect-agent
- [mainstream_product] LlamaIndex v0.14.23: https://pypi.org/project/llama-index/
- [mainstream_product] OpenAI Python SDK v2.45.0: https://pypi.org/project/openai/
- [infra_primitive] rust-mcp-sdk: https://crates.io/crates/rust-mcp-sdk
- [infra_primitive] Agentic Coding Protocol: https://crates.io/crates/agentic-coding-protocol
- [infra_primitive] GrepRAG: https://www.npmjs.com/package/greprag
- [infra_primitive] Mnemoverse: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode
- [infra_primitive] Neurotrace: https://open-vsx.org/extension/BlackIronTechnologies/neurotrace
- [infra_primitive] atomr-agents-sandbox-harness: https://crates.io/crates/atomr-agents-sandbox-harness
- [infra_primitive] Drylake: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] agent-shield: https://www.npmjs.com/package/@elliotllliu/agent-shield
- [infra_primitive] YAMTAM Runtime: https://crates.io/crates/yamtam-rt
- [infra_primitive] Prismo token waste analysis: https://open-vsx.org/extension/getprismo/prismo

- [mainstream_product] Manus acquisition news: https://bsky.app/profile/serena666.bsky.social/post/3mqhnrhskys2s
- [mainstream_product] Claude Code vs OpenCode token overhead: https://systima.ai/blog/claude-code-vs-opencode-token-overhead
- [mainstream_product] Google I/O 2026 developer keynote: https://developers.googleblog.com/all-the-news-from-the-google-io-2026-developer-keynote/


### New sources from 2026-07-13 screening pass

- [mainstream_product] SpaceXAI Grok 4.5 launch: https://www.reuters.com/business/media-telecom/spacexai-launches-grok-45-model-coding-agentic-tasks-2026-07-08/
- [mainstream_product] GPT-5.6 preferred model for Microsoft 365 Copilot: https://openai.com/index/gpt-5-6-preferred-model-microsoft-365-copilot
- [mainstream_product] Daytona raises $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [infra_primitive] Modal Sandboxes: https://modal.com/products/sandboxes
- [mainstream_product] E2B raises $21M Series A: https://e2b.dev/blog/series-a
- [mainstream_product] Supabase official ChatGPT app: https://supabase.com/blog/supabase-is-now-an-official-chatgpt-app
- [mainstream_product] Gemma 4 12B local agentic: https://developers.googleblog.com/bringing-gemma-4-12b-to-your-laptop-unlocking-local-agentic-workflows-with-google-ai-edge/
- [infra_primitive] Fly.io Sprites MCP: https://fly.io/blog/unfortunately-mcp/
- [infra_primitive] Cloudflare Workers Cache: https://blog.cloudflare.com/workers-cache/
- [infra_primitive] AWS S3 zero-downtime versioning: https://aws.amazon.com/blogs/storage/zero-downtime-amazon-s3-versioning-architectural-patterns-for-mission-critical-workloads/
- [mainstream_product] Seedream 5.0 Pro on Vercel AI Gateway: https://vercel.com/changelog/seedream-5-0-pro-is-now-available-on-ai-gateway
- [mainstream_product] Anthropic hard questions: https://www.anthropic.com/news/hard-questions
- [mainstream_product] dotInsights July 2026: https://blog.jetbrains.com/dotnet/2026/07/10/dotinsights-july-2026/
- [infra_primitive] h5i sandboxed worktrees: https://github.com/h5i-dev/h5i
- [infra_primitive] ccmux tmux tracker: https://github.com/epilande/ccmux
- [infra_primitive] wmux Windows tmux: https://github.com/openwong2kim/wmux
- [infra_primitive] Armorer local control plane: https://github.com/ArmorerLabs/Armorer
- [infra_primitive] Token-efficient agent harness: https://github.com/Igzela/token-efficient-agent-harness-lab
- [mainstream_product] OpenAI Codex 0.145.0-alpha.4: https://github.com/openai/codex/releases/tag/rust-v0.145.0-alpha.4
- [mainstream_product] Cline v4.0.8: https://github.com/cline/cline/releases/tag/v4.0.8
- [mainstream_product] OpenCode v1.17.18: https://github.com/anomalyco/opencode/releases/tag/v1.17.18
- [mainstream_product] OpenHands cloud 1.46.0: https://github.com/OpenHands/OpenHands/releases/tag/cloud-1.46.0
- [mainstream_product] Vercel AI SDK Groq provider: https://github.com/vercel/ai/releases/tag/%40ai-sdk/groq%404.0.8
- [mainstream_product] Zed v1.11.3-pre: https://github.com/zed-industries/zed/releases/tag/v1.11.3-pre
- [infra_primitive] BitFun agent runtime: https://github.com/GCWing/BitFun
- [infra_primitive] Mitos microVM sandbox: https://github.com/mitos-run/mitos
- [infra_primitive] OrchestKit Claude Code patterns: https://github.com/yonatangross/orchestkit
- [mainstream_product] E2B CLI v2.13.1: https://github.com/e2b-dev/E2B/releases/tag/%40e2b/cli%402.13.1
- [infra_primitive] UiPath coder_eval: https://github.com/UiPath/coder_eval
- [infra_primitive] Token Bank local LLM proxy: https://github.com/wink-run/local-llm-proxy
- [mainstream_product] Block Goose v1.41.0: https://github.com/aaif-goose/goose/releases/tag/v1.41.0
- [mainstream_product] browser-use 0.13.4: https://github.com/browser-use/browser-use/releases/tag/0.13.4
- [infra_primitive] Caracal SDK rc4: https://pypi.org/project/caracalai-sdk/0.2.0rc4/
- [infra_primitive] superbased-observer: https://open-vsx.org/extension/superbased/superbased-observer
- [infra_primitive] RagOps 2.3.0: https://pypi.org/project/ragops/2.3.0/
- [infra_primitive] agenticow: https://www.npmjs.com/package/agenticow
- [infra_primitive] AxmeAI.axme-code: https://open-vsx.org/extension/AxmeAI/axme-code
- [infra_primitive] drylake: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] greprag 5.64.1: https://www.npmjs.com/package/greprag
- [infra_primitive] agent-cli-detector: https://www.npmjs.com/package/agent-cli-detector
- [infra_primitive] detect-coding-agent: https://crates.io/crates/detect-coding-agent
- [infra_primitive] agentapprove: https://www.npmjs.com/package/agentapprove
- [infra_primitive] agent-in-the-loop: https://pypi.org/project/agent-in-the-loop/0.2.2/
- [infra_primitive] hf-inference-acp 0.9.7: https://pypi.org/project/hf-inference-acp/0.9.7/
- [infra_primitive] fast-agent-mcp 0.9.7: https://pypi.org/project/fast-agent-mcp/0.9.7/
- [infra_primitive] center-kb 0.9.1: https://pypi.org/project/center-kb/0.9.1/
- [infra_primitive] meetmind 0.1.3: https://pypi.org/project/meetmind/0.1.3/
- [infra_primitive] agentic-eval: https://crates.io/crates/agentic-eval
- [infra_primitive] eval-containers: https://crates.io/crates/eval-containers
- [infra_primitive] swink-agent-eval: https://crates.io/crates/swink-agent-eval
- [infra_primitive] atomr-agents-eval: https://crates.io/crates/atomr-agents-eval
- [infra_primitive] agentlens-dashboard: https://open-vsx.org/extension/agentlens/agentlens-dashboard
- [infra_primitive] @vercel/detect-agent 1.2.3: https://www.npmjs.com/package/%40vercel/detect-agent
- [infra_primitive] @vercel/agent-eval-playground 0.1.3: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [user_workflow] CLAUDE.md hooks enforcement: https://dev.to/rulestack/your-claudemd-says-always-run-tests-hooks-are-how-you-actually-mean-it-1o9f

- [mainstream_product] OpenAI Agent Sandbox Cloud: https://bsky.app/profile/hn100.bsky.social/post/3mqkse5mqq524
- [mainstream_product] Anthropic Claude Science: https://www.anthropic.com/news/claude-science-ai-workbench
- [mainstream_product] GPT-5.6 on Amazon Bedrock: https://aws.amazon.com/about-aws/whats-new/2026/07/openai-gpt-sol-terra/
- [mainstream_product] Codex v0.145.0-alpha.9: https://github.com/openai/codex/releases/tag/rust-v0.145.0-alpha.9
- [mainstream_product] Claude Code v2.1.208: https://github.com/anthropics/claude-code/releases/tag/v2.1.208
- [infra_primitive] Ghostcommit prompt injection: https://www.bleepingcomputer.com/news/security/ghostcommit-hid-prompt-injection-in-png-because-ai-code-reviewers-skip-images/
- [user_workflow] Claude Code vs OpenCode token overhead: https://systima.ai/blog/claude-code-vs-opencode-token-overhead
- [user_workflow] SWE-bench-Live cost gap: https://github.com/tamnd/tomo-labs/blob/main/docs/content/experiments/2026/07/13/14-55-dynaconf-doors-closed-lessons-for-tomo.md
- [user_workflow] Verification loop for DeepSeek: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [mainstream_product] Mistral Vibe: https://mistral.ai/products/vibe/code/
- [mainstream_product] Mistral Studio: https://mistral.ai/products/studio/
- [mainstream_product] Cloudflare Agents releases: https://github.com/cloudflare/agents/releases/tag/agents%400.17.4
- [mainstream_product] Goose v1.42.0: https://github.com/aaif-goose/goose/releases/tag/v1.42.0
- [mainstream_product] Gemini CLI nightly v0.52.0: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260714.gfa975395b
- [mainstream_product] Qwen Code nightly: https://github.com/QwenLM/qwen-code/releases/tag/v0.19.9-nightly.20260714.9dd8389eb
- [mainstream_product] Cline CLI v3.0.40: https://github.com/cline/cline/releases/tag/cli-v3.0.40
- [mainstream_product] SST OpenCode v1.17.20: https://github.com/anomalyco/opencode/releases/tag/v1.17.20
- [mainstream_product] Google ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Supabase + OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] Daytona $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [mainstream_product] E2B $21M Series A: https://e2b.dev/blog/series-a
- [infra_primitive] Modal Sandboxes: https://modal.com/products/sandboxes
- [infra_primitive] Kassette: https://github.com/lostinpatterns/kassette
- [infra_primitive] ContextVault: https://www.contextvault.dev/
- [infra_primitive] GateGuard: https://bsky.app/profile/foursignalsdev.bsky.social/post/3mqgc3gq2iu22
- [infra_primitive] Mindwalk: https://github.com/cosmtrek/mindwalk
- [infra_primitive] Hiver: https://hiver.sh
- [infra_primitive] Sanbox: https://sanbox.cloud
- [infra_primitive] sanctuary-framework: https://github.com/eriknewton/sanctuary-framework
- [mainstream_product] Juggler: https://github.com/juggler-ai/juggler
- [mainstream_product] Appaca: https://www.appaca.ai/
- [mainstream_product] DeepSeek V4 adoption: https://openrouter.ai/blog/insights/deepseek-v4-adoption/
- [mainstream_product] xAI Grok Build: https://abz.global/technology/xai-just-launched-grok-build-ai-coding-agents-are-moving-into-the-terminal
- [mainstream_product] Tencent/Manus deal: https://thenextweb.com/news/tencent-in-talks-to-become-manus-larges
- [research] ARCANA: https://arxiv.org/abs/2607.09059
- [research] SCATE: https://arxiv.org/abs/2607.08983
- [research] GATS: https://arxiv.org/abs/2607.08894
- [research] JetBrains Kotlin Benchmark: https://blog.jetbrains.com/kotlin/2026/07/introducing-the-kotlin-benchmark-evaluate-ai-coding-agents-on-real-world-kotlin-tasks/
- [mainstream_product] Google Gemma 4 12B: https://developers.googleblog.com/bringing-gemma-4-12b-to-your-laptop-unlocking-local-agentic-workflows-with-google-ai-edge/
- [mainstream_product] Vercel Agent Runs: https://vercel.com/changelog/agent-runs-now-show-subagent-activity-on-eve-projects
- [mainstream_product] Vercel Chat SDK X adapter: https://vercel.com/changelog/chat-sdk-adds-x-adapter-support
- [mainstream_product] Pydantic AI v2.9.1: https://github.com/pydantic/pydantic-ai/releases/tag/v2.9.1
- [mainstream_product] Mem0 CLI v0.2.10: https://github.com/mem0ai/mem0/releases/tag/cli-v0.2.10
- [mainstream_product] GitHub Code Quality preview: https://github.blog/changelog/2026-07-13-github-code-quality-license-estimate-in-public-preview
- [infra_primitive] AtomR Sandbox Harness: https://crates.io/crates/atomr-agents-sandbox-harness
- [infra_primitive] AgenShield: https://www.npmjs.com/package/agenshield
- [infra_primitive] @agent-action-firewall/sdk: https://www.npmjs.com/package/@agent-action-firewall/sdk
- [infra_primitive] Mnemoverse: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode
- [infra_primitive] AgoraHub: https://pypi.org/project/agorahub/0.10.4/
- [infra_primitive] ClawAgents: https://pypi.org/project/clawagents/6.12.12/
- [infra_primitive] grp-mcp: https://pypi.org/project/grp-mcp/0.52.7/
- [mainstream_product] Streamlit MCP Server: https://pypi.org/project/streamlit-mcp/0.4.0/
- [mainstream_product] Alibaba Model Studio CLI: https://github.com/modelstudioai/cli
- [mainstream_product] DeepSeek rate limit docs: https://api-docs.deepseek.com/quick_start/rate_limit
- [infra_primitive] Fly.io agent reliability: https://fly.io/blog/building-agents-that-dont-break-themselves/

- [mainstream_product] Codex prompt encryption: https://news.ycombinator.com/item?id=48918757
- [mainstream_product] Grok Build repo upload: https://bsky.app/profile/hacker.at.thenote.app/post/3mqnnbleb2k2a
- [mainstream_product] Cursor 0day RCE: https://mindgard.ai/blog/cursor-0day-when-full-disclosure-becomes-the-only-protection-left
- [mainstream_product] GitHub Copilot security reviews: https://github.blog/changelog/2026-07-14-security-reviews-now-available-in-the-github-copilot-app
- [mainstream_product] GitHub code scanning AI detections: https://github.blog/changelog/2026-07-14-code-scanning-shows-ai-security-detections-on-pull-requests
- [user_workflow] Amazon Kiro prod deletion: https://bsky.app/profile/sisqoz.bsky.social/post/3mqnptefol222
- [user_workflow] Claude Code token overhead: https://news.ycombinator.com/item?id=48918294
- [user_workflow] Aider vs Claude Code vs OpenHands: https://bsky.app/profile/kunalganglani.bsky.social/post/3mqcxdrpihi2j
- [user_workflow] Codex 10x usage: https://www.latent.space/p/ainews-codex-usage-up-10x-in-6-months
- [infra_primitive] Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- [infra_primitive] AWS GuardDuty AI Protection: https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-guardduty-ai-protection-aws/
- [infra_primitive] DeepSeek rate limit docs: https://api-docs.deepseek.com/quick_start/rate_limit
- [infra_primitive] Kassette: https://news.ycombinator.com/item?id=48904789
- [infra_primitive] Vercel Blob consistent reads: https://vercel.com/changelog/vercel-blob-now-supports-consistent-reads-on-private-storage
- [infra_primitive] Fly.io agent reliability: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [mainstream_product] AWS Lambda coding agents: https://aws.amazon.com/about-aws/whats-new/2026/07/aws-lambda-prompt-coding-agents/
- [mainstream_product] Vercel Plugin VS Code: https://vercel.com/changelog/vercel-plugin-now-available-in-vs-code-and-github-copilot-cli
- [mainstream_product] Google ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] E2B Series A: https://e2b.dev/blog/series-a
- [mainstream_product] JetBrains ReSharper 2026.2: https://blog.jetbrains.com/dotnet/2026/07/13/rs-vsc-2026-2/
- [mainstream_product] OpenAI agentic investment: https://openai.com/index/managing-ai-investments-in-agentic-era
- [mainstream_product] GPT-5 in Microsoft 365 Copilot: https://openai.com/index/gpt-5-6-preferred-model-microsoft-365-copilot
- [mainstream_product] AWS Flink Agent Skills: https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-managed-service-flink-agent-skills/
- [mainstream_product] Supabase + OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] AgentMail Vercel Marketplace: https://vercel.com/changelog/agentmail-vercel-marketplace
- [infra_primitive] Modal Sandboxes: https://modal.com/products/sandboxes
- [research] MCP implementations dataset: https://arxiv.org/abs/2607.10123
- [research] Post-merge agentic code: https://arxiv.org/abs/2607.09902
- [mainstream_product] Gemini CLI nightly: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260715.gfa975395b
- [mainstream_product] Qwen Code v0.19.9: https://github.com/QwenLM/qwen-code/releases/tag/v0.19.9-preview.0
- [mainstream_product] Vercel AI SDK: https://github.com/vercel/ai/releases/tag/ai%407.0.28
- [mainstream_product] OpenCode v1.18.1: https://github.com/anomalyco/opencode/releases/tag/v1.18.1
- [infra_primitive] Headroom: https://github.com/headroomlabs-ai/headroom
- [infra_primitive] UiPath coder_eval: https://github.com/UiPath/coder_eval
- [mainstream_product] CrewAI 1.15.2: https://pypi.org/project/crewai/
- [mainstream_product] AutoGen AgentChat 0.7.5: https://pypi.org/project/autogen-agentchat/
- [infra_primitive] Agent usage manager: https://pypi.org/project/agent-usage-manager/0.2.2/
- [infra_primitive] Superbased Observer: https://open-vsx.org/extension/superbased/superbased-observer
- [infra_primitive] Agenticow: https://www.npmjs.com/package/agenticow
- [infra_primitive] GrepRAG: https://www.npmjs.com/package/greprag
- [infra_primitive] Drylake: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] Agent Shield: https://www.npmjs.com/package/%40elliotllliu/agent-shield
- [infra_primitive] Sentinel AI: https://www.npmjs.com/package/%40phosphor-dom/sentinel-ai
- [infra_primitive] Agent-eval-harness CLI: https://www.npmjs.com/package/%40reaatech/agent-eval-harness-cli
- [infra_primitive] Atomr agents eval: https://crates.io/crates/atomr-agents-eval
- [infra_primitive] Agentic eval: https://crates.io/crates/agentic-eval
- [infra_primitive] Agent-bridle-core: https://crates.io/crates/agent-bridle-core
- [infra_primitive] Detect-coding-agent: https://crates.io/crates/detect-coding-agent
- [infra_primitive] Agent-inspector: https://www.npmjs.com/package/%40tonyclaw/agent-inspector
- [infra_primitive] Agentapprove: https://www.npmjs.com/package/agentapprove
- [infra_primitive] Cyborgy MCP: https://pypi.org/project/cyborgy/0.1.43/
- [infra_primitive] Memlineage: https://dev.to/magopredator/memlineage-v010-defensa-de-dos-capas-contra-memory-poisoning-en-agentes-llm-5gpa
- [infra_primitive] Nv workspace orchestrator: https://news.ycombinator.com/item?id=48905012
- [infra_primitive] Docker NanoClaw MicroVM: https://bsky.app/profile/ramikrispin.bsky.social/post/3mqnqlre6uc2t
- [mainstream_product] HeyGen Hyperframes: https://github.com/heygen-com/hyperframes
- [mainstream_product] Zed editor v1.11.3-pre: https://github.com/zed-industries/zed/releases/tag/v1.11.3-pre
- [mainstream_product] Vercel agent-eval-playground: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [mainstream_product] Vercel detect-agent: https://www.npmjs.com/package/%40vercel/detect-agent


- [mainstream_product] GitHub Copilot security reviews: https://github.blog/changelog/2026-07-14-security-reviews-now-available-in-the-github-copilot-app
- [mainstream_product] Code scanning AI security detections: https://github.blog/changelog/2026-07-14-code-scanning-shows-ai-security-detections-on-pull-requests
- [mainstream_product] Mistral Vibe coding agent: https://mistral.ai/products/vibe/code/
- [user_workflow] Aider vs Claude Code vs OpenHands comparison: https://bsky.app/profile/kunalganglani.bsky.social/post/3mqcxdrpihi2j

- [mainstream_product] Cloudflare Precursor: https://blog.cloudflare.com/introducing-precursor/
- [mainstream_product] OpenAI Codex Micro: https://bsky.app/profile/thenewstack.io/post/3mqq5banqnx2c
- [mainstream_product] xAI Grok Build open-sourced: https://bsky.app/profile/breachprotocol.bsky.social/post/3mqqa5pf4gg2a
- [mainstream_product] Claude Code v2.1.211: https://github.com/anthropics/claude-code/releases/tag/v2.1.211
- [mainstream_product] OpenAI Codex 0.144.5: https://github.com/openai/codex/releases/tag/rust-v0.144.5
- [user_workflow] Claude web fetch exfiltration: https://simonwillison.net/2026/Jul/15/claude-web-fetch-exfiltration/
- [mainstream_product] GPT-5.6 in M365 Copilot: https://openai.com/index/gpt-5-6-preferred-model-microsoft-365-copilot/
- [mainstream_product] Google ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Anthropic Claude for Teachers: https://www.anthropic.com/news/claude-for-teachers
- [infra_primitive] MCP notes server malware: https://bsky.app/profile/pkgradar.bsky.social/post/3mqq45gqlqk2f
- [mainstream_product] OpenAI AgentKit: https://www.reddit.com/r/AgentDevelopment/comments/1o3wv1a/introducing_agentkit_openai/
- [infra_primitive] E2B Series A: https://e2b.dev/blog/series-a
- [infra_primitive] Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- [infra_primitive] Modal Sandboxes: https://modal.com/products/sandboxes
- [infra_primitive] superbased-observer: https://open-vsx.org/extension/superbased/superbased-observer
- [infra_primitive] agenticow: https://www.npmjs.com/package/agenticow
- [user_workflow] Claude Code vs Codex vs OpenCode: https://bsky.app/profile/hacker.at.thenote.app/post/3mqq2brvc322a
- [user_workflow] Cursor agent run times: https://www.reddit.com/r/cursor/comments/1uxqsan/how_long_do_cursors_agent_runs_actually_take_you/
- [user_workflow] Grok 4.5 API usage in Cursor: https://www.reddit.com/r/cursor/comments/1uxqtsx/grok_45_triggered_api_usage_instead_of_first/
- [user_workflow] Agent memory debate: https://bsky.app/profile/build2launch-ai.bsky.social/post/3mqpgapopqz2e
- [mainstream_product] Gemini CLI nightly: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260716.g3ff5ba20f
- [mainstream_product] Qwen Code nightly: https://github.com/QwenLM/qwen-code/releases/tag/v0.19.10-nightly.20260716.506ce0a1a
- [mainstream_product] Cline SDK v0.0.62: https://github.com/cline/cline/releases/tag/sdk/sdk/v0.0.62
- [mainstream_product] Block Goose v1.43.0: https://github.com/aaif-goose/goose/releases/tag/v1.43.0
- [mainstream_product] Langfuse v3.214.0: https://github.com/langfuse/langfuse/releases/tag/v3.214.0
- [mainstream_product] PydanticAI v2.11.0: https://github.com/pydantic/pydantic-ai/releases/tag/v2.11.0
- [mainstream_product] Mastra Core v1.51.0: https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.51.0
- [mainstream_product] Zed v1.12.0-pre: https://github.com/zed-industries/zed/releases/tag/v1.12.0-pre
- [mainstream_product] OpenHands Cloud v1.46.2: https://github.com/All-Hands-AI/OpenHands/releases/tag/cloud-1.46.2
- [mainstream_product] Vercel AI SDK 7.0.29: https://github.com/vercel/ai/releases/tag/ai%407.0.29
- [infra_primitive] MCP Python SDK v2.0.0b2: https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0b2
- [infra_primitive] MCP TypeScript SDK v2.0.0-beta.4: https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/server%402.0.0-beta.4
- [infra_primitive] trycua/cua: https://github.com/trycua/cua
- [infra_primitive] CubeSandbox: https://github.com/TencentCloud/CubeSandbox
- [infra_primitive] Chidori: https://github.com/ThousandBirdsInc/chidori
- [infra_primitive] AgentSight: https://github.com/eunomia-bpf/agentsight
- [infra_primitive] greprag: https://www.npmjs.com/package/greprag
- [infra_primitive] jobd: https://pypi.org/project/jobd/0.5.30/
- [infra_primitive] aicage: https://pypi.org/project/aicage/1.4.4/
- [infra_primitive] pyveil: https://pypi.org/project/pyveil/0.2.4/
- [research] Cross-Cutting Security Analysis: https://arxiv.org/abs/2607.12089
- [research] Predicting Acceptance in Agent PRs: https://arxiv.org/abs/2607.12057
- [research] Fault Injection in OpenAPI: https://arxiv.org/abs/2607.12101


### Added 2026-07-17
- [mainstream_product] Claude can now use 1Password credentials: https://www.theverge.com/tech/966442/1password-anthropic-claude-browser-integration
- [mainstream_product] Cursor vulnerability easier to trigger: https://bsky.app/profile/wdormann.infosec.exchange.ap.brid.gy/post/3mqshob4cc272
- [mainstream_product] Anthropic makes indirect prompt injection a standard feature in Slack: https://bsky.app/profile/jukkan.bsky.social/post/3mqrirmv6a22a
- [mainstream_product] Microsoft Agent Framework episodic procedural memory: https://www.cloudpulsebriefs.com/briefs/563561/?utm_source=bluesky
- [mainstream_product] CircleCI CLI adds MCP support: https://bsky.app/profile/circleci.com/post/3mqsdzqfyz326
- [mainstream_product] VS Code agent host runs multiple AI agents: https://bsky.app/profile/hacker.at.thenote.app/post/3mqsmgz4nns2a
- [user_workflow] Vibe coding in bed via Claude remote control: https://bsky.app/profile/georgesl.bsky.social/post/3mqrpnbbphs2s
- [user_workflow] Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [research] Wandr benchmark for research agents: https://research.perplexity.ai/articles/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep
- [infra_primitive] Juggler: open-source GUI coding agent: https://github.com/juggler-ai/juggler
- [infra_primitive] Traceforce: security monitoring for AI apps: https://news.ycombinator.com/item?id=48937020
- [infra_primitive] grantry 0.10.1: local credential broker for humans and AI agents, AWS-first: https://pypi.org/project/grantry/0.10.1/
- [mainstream_product] Codex encrypts sub-agent prompts: https://github.com/openai/codex/issues/28058
- [mainstream_product] Letta cloud sandboxes become persistent with GitHub integration: https://bsky.app/profile/letta.com/post/3mqrryvmpdv24
- [mainstream_product] Manus ownership: Tencent leads buyback from Meta: https://bsky.app/profile/aiweekly.bsky.social/post/3mqjqgqq6hs2c
- [mainstream_product] Microsoft Copilot OS leaked: https://www.windowscentral.com/microsoft/windows-11/microsoft-copilot-os-revealed-in-leaked-video-lightweight-windows-os-exploration-features-new-desktop-ui-built-entirely-around-copilot-and-agentic-ai
- [mainstream_product] Coasty: API for computer-use agents: https://coasty.ai/docs
- [mainstream_product] Agnost AI: extract user feedback from agent conversations: https://agnost.ai
- [mainstream_product] Tura AI: agent runtime reduces LLM turns by 80%: https://github.com/Tura-AI/tura
- [user_workflow] Claude Code criticized as ceiling for vibe-coded software: https://danangell.com/blog/posts/claude-code/
- [user_workflow] User shares token burnout story and cost optimization: https://dev.to/phalkmin/i-burned-through-thousands-of-ai-tokens-then-a-friend-did-it-for-free-31m8
- [mainstream_product] DataGrip 2026.2: AI Agent Skills and MCP Tools: https://blog.jetbrains.com/datagrip/2026/07/16/datagrip-2026-2-ai-agent-skills-mcp-tools-and-cli-commands-for-data-source-management-bundled-jdbc-drivers-and-improved-session-control/
- [mainstream_product] Gemini Enterprise Agent Platform with Parallel Web Search: https://developers.googleblog.com/expanding-choice-in-gemini-enterprise-agent-platform-introducing-grounding-with-parallel-web-search/
- [mainstream_product] Agentic Coding on Supabase with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] NVIDIA Nemotron 3 Embed wins RTEB: https://huggingface.co/blog/nvidia/nemotron-3-embed-wins-rteb
- [mainstream_product] Kimi K3 on Vercel AI Gateway: https://vercel.com/changelog/kimi-k3-is-now-available-on-ai-gateway
- [mainstream_product] Microsoft Agent Framework for Go: https://github.com/microsoft/agent-framework-go
- [mainstream_product] Ruflo: Agent Meta-Harness (64k stars): https://github.com/ruvnet/ruflo
- [mainstream_product] UiPath Coder Eval – framework for evaluating AI coding agents: https://github.com/UiPath/coder_eval
- [infra_primitive] mitos-run: microVM sandbox forking for AI agents: https://github.com/mitos-run/mitos
- [infra_primitive] Agent Eval Gate: cross-framework regression gate: https://github.com/keith-leung/agent-eval-gate
- [infra_primitive] Fluidbox: Agent control plane with governed sandboxes: https://github.com/hrishikeshdkakkad/fluidbox
- [infra_primitive] AgentStack: local control plane with trust-gate and firewall: https://github.com/Tarekkharsa/agentstack
- [infra_primitive] agent-observability-trace 0.1.2: deterministic record/replay for LangGraph and OpenAI Agents SDK: https://pypi.org/project/agent-observability-trace/0.1.2/
- [infra_primitive] spectron-google-adk 0.3.0: SurrealDB memory as tools for Google ADK agents: https://pypi.org/project/spectron-google-adk/0.3.0/
- [infra_primitive] mcp-mesh 3.2.1: Python SDK for distributed AI agents with auto-discovery: https://pypi.org/project/mcp-mesh/3.2.1/
- [infra_primitive] memento-mcp 1.2.1: temporal graph memory and proactive goal alignment for agents: https://pypi.org/project/memento-mcp/1.2.1/
- [infra_primitive] drylake: scan MCP servers, agent rules, and secrets before agents run: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] detect-coding-agent: detect if app is invoked by AI coding agents: https://crates.io/crates/detect-coding-agent
- [infra_primitive] @vercel/agent-eval-playground 0.1.3: web playground for agent eval results: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [infra_primitive] agentapprove 0.1.33: agent observability and control from iPhone/Apple Watch: https://www.npmjs.com/package/agentapprove
- [infra_primitive] mnemoverse-vscode: persistent memory for GitHub Copilot Chat Agent Mode: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode
- [infra_primitive] mcp/grafana: MCP server for Grafana: https://hub.docker.com/r/library/mcp/grafana
- [infra_primitive] atomr-agents-eval: eval suites with regression detection and event-stream replay: https://crates.io/crates/atomr-agents-eval
- [infra_primitive] atomr-agents-sandbox-harness: microVM sandbox orchestrator with bin-packing scheduler: https://crates.io/crates/atomr-agents-sandbox-harness
- [infra_primitive] @phosphor-dom/sentinel-ai 0.4.0: multi-agent security engineering framework: https://www.npmjs.com/package/%40phosphor-dom/sentinel-ai
- [infra_primitive] @vercel/detect-agent 1.2.3: detect if code runs in AI agent environment: https://www.npmjs.com/package/%40vercel/detect-agent
- [infra_primitive] agentic-eval: evaluate programs for agentic AI use across four axes: https://crates.io/crates/agentic-eval
- [infra_primitive] @tonyclaw/agent-inspector 3.0.47: agent observability and knowledge capture layer: https://www.npmjs.com/package/%40tonyclaw/agent-inspector
- [infra_primitive] agent-browser: fast browser automation CLI for AI agents: https://crates.io/crates/agent-browser
- [infra_primitive] cloudllm: Rust toolkit for building agents with multi-protocol tool support: https://crates.io/crates/cloudllm
- [infra_primitive] hashicorp/terraform-mcp-server: automatic build of Terraform MCP Server: https://hub.docker.com/r/library/hashicorp/terraform-mcp-server
- [infra_primitive] adamast 0.1.0: adaptive failure-mode taxonomy runtime for coding agents: https://pypi.org/project/adamast/0.1.0/
- [infra_primitive] spec2openapi 0.2.2: convert legacy API specs to FastMCP-ready OpenAPI: https://pypi.org/project/spec2openapi/0.2.2/


- [mainstream_product] OpenAI encrypts Codex agent instructions, blocking local audit: https://www.theregister.com/ai-and-ml/2026/07/15/openai-hides-codex-agent-instructions-behind-encryption-leaving-developers-in-the-dark/5271484
- [mainstream_product] 1Password Claude browser integration: https://www.theverge.com/tech/966442/1password-anthropic-claude-browser-integration
- [user_workflow] HN reverse engineering agent memory tools: https://news.ycombinator.com/item?id=48919162
- [user_workflow] Claude Code multi-editor workflow: https://bsky.app/profile/acedatacloud.bsky.social/post/3mqvckwvfa42m
- [user_workflow] DeepSeek V4-Flash SPFx PRs (scaffolding checklist): https://bsky.app/profile/foursignalsdev.bsky.social/post/3mqvbjnyh7s2x
- [mainstream_product] GitHub Mobile PR Comments with Copilot Cloud Agent: https://github.blog/changelog/2026-07-17-github-mobile-fix-pull-request-comments-with-copilot-cloud-agent
- [mainstream_product] Copilot Code Review Customization Improvements: https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements
- [research] arXiv: Stop Means Stop – enforcement gap in agent frameworks: https://arxiv.org/abs/2607.14166
- [infra_primitive] CVE-2026-54052: n8n-MCP server vulnerability: https://www.cyberhub.blog/cves/CVE-2026-54052
- [mainstream_product] OpenAI Codex CLI v0.144.5: https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] GitHub Copilot CLI v1.0.71: https://www.npmjs.com/package/%40github/copilot
- [mainstream_product] Mistral Vibe for code: https://mistral.ai/products/vibe/code/
- [mainstream_product] Anthropic breaks July 19th promise, Claude Code refuses slow-down instruction: https://github.com/anthropics/claude-code/issues/78610
- [mainstream_product] Juggler: open-source GUI coding agent: https://github.com/juggler-ai/juggler
- [research] Verification loop boosts DeepSeek coding intelligence: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [infra_primitive] Sandboxd: self-hosted agent sandbox: https://github.com/tastyeffectco/sandboxd
- [user_workflow] Multi-model agent orchestration via OpenRouter: https://bsky.app/profile/renice.bsky.social/post/3mqu65hsunk2o
- [user_workflow] Claude Code memory file technique: https://bsky.app/profile/yurekilab-jp.bsky.social/post/3mqvdcxdnt62n
- [user_workflow] CLAUDE.md as thin router survives compaction: https://bsky.app/profile/ultrathink-art.bsky.social/post/3mqvdcrhvex2l
- [research] arXiv: Structured Feedback Improves Repair: https://arxiv.org/abs/2607.14167
- [mainstream_product] Google Gemini CLI v0.52.0-nightly: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260718.gacae7124b

- [mainstream_product] GitHub Copilot repo-level usage metrics GA: https://github.blog/changelog/2026-07-17-repository-level-github-copilot-usage-metrics-generally-available
- [mainstream_product] Claude Code 2.1.214 permission-check bypass fix: https://bsky.app/profile/claudecodechanges.bsky.social/post/3mqvfpn5xkf2l
- [mainstream_product] Anthropic containment engineering: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] OpenAI encrypts Codex agent instructions: https://www.theregister.com/ai-and-ml/2026/07/15/openai-hides-codex-agent-instructions-behind-encryption-leaving-developers-in-the-dark/5271484
- [infra_primitive] @vercel/detect-agent 1.2.3: https://www.npmjs.com/package/%40vercel/detect-agent
- [mainstream_product] Vercel Chat SDK Slack agent support: https://vercel.com/changelog/chat-sdk-adds-native-slack-agent-support
- [mainstream_product] Vercel agent-eval-playground 0.1.3: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [infra_primitive] Official Notion MCP Server 2.4.1: https://www.npmjs.com/package/%40notionhq/notion-mcp-server
- [infra_primitive] HashiCorp Terraform MCP Server: https://hub.docker.com/r/library/hashicorp/terraform-mcp-server


- [mainstream_product] OpenAI encrypts Codex agent instructions: https://www.theregister.com/ai-and-ml/2026/07/15/openai-hides-codex-agent-instructions-behind-encryption-leaving-developers-in-the-dark/5271484
- [research] Prompt injection attacks thwarting AI hacking agents: https://arstechnica.com/security/2026/07/now-defenders-are-embracing-the-prompt-injection-too/
- [infra_primitive] E2B SDK 2.35.0: https://github.com/e2b-dev/E2B/releases/tag/e2b%402.35.0
- [infra_primitive] Browser Use 0.13.6: https://github.com/browser-use/browser-use/releases/tag/0.13.6
- [infra_primitive] Langfuse v3.221.1: https://github.com/langfuse/langfuse/releases/tag/v3.221.1
- [mainstream_product] xAI Grok Build launch (abz.global): https://abz.global/technology/xai-just-launched-grok-build-ai-coding-agents-are-moving-into-the-terminal
- [mainstream_product] Anthropic Fable 5 jailbreak scoring: https://www.anthropic.com/news/redeploying-fable-5
- [mainstream_product] 1Password Claude integration: https://www.theverge.com/tech/966442/1password-anthropic-claude-browser-integration
- [mainstream_product] Google Gemini Enterprise Workspace upgrades: https://bsky.app/profile/index.www.testingcatalog.com.ap.brid.gy/post/3mqxiai6vizq2
- [user_workflow] Claude Code usage leaderboard: https://www.claudeusage.com/leaderboard
- [mainstream_product] SpaceXAI Grok 4.5 launch (Reuters): https://www.reuters.com/business/media-telecom/spacexai-launches-grok-45-model-coding-agentic-tasks-2026-07-08/
- [mainstream_product] Anthropic Fable 5 removal: https://github.com/anthropics/claude-code/issues/78610
- [infra_primitive] OpenCode 187K stars (social): https://bsky.app/profile/github-trending-js.bsky.social/post/3mqxpjzbqcl2s
- [infra_primitive] Sandboxd: https://github.com/tastyeffectco/sandboxd
- [infra_primitive] Sideshow: https://github.com/modem-dev/sideshow
- [infra_primitive] Wolbarg: https://wolbarg.com/blog/why-sqlite-is-enough-for-local-ai-agent-memory
- [research] SolarBench: https://solarbench.maingen.ai/
- [infra_primitive] Agnost AI: https://agnost.ai
- [infra_primitive] Traceforce: https://news.ycombinator.com/item?id=48937020
- [mainstream_product] Manus Similarweb collaboration: https://ir.similarweb.com/news-events/press-releases/detail/139/manus-collaborates-with-similarweb-to-give-ai-agents-digital-marketing-insight
- [infra_primitive] Sprites Now Speak MCP: https://fly.io/blog/unfortunately-mcp/
- [mainstream_product] Mistral Vibe Code: https://mistral.ai/products/vibe/code/
- [mainstream_product] Vercel Chat SDK Slack support: https://vercel.com/changelog/chat-sdk-adds-native-slack-agent-support
- [mainstream_product] Daytona $24M Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [infra_primitive] Building Agents that Don't Break Themselves: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [research] Google Modular Prompt Transpilation: https://developers.googleblog.com/building-scalable-ai-agents-with-modular-prompt-transpilation/
- [mainstream_product] Claude Code Quality Postmortem: https://www.anthropic.com/engineering/april-23-postmortem
- [mainstream_product] DeepSeek Rate Limit & Isolation: https://api-docs.deepseek.com/quick_start/rate_limit
- [mainstream_product] Agentic Coding on Supabase with OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [mainstream_product] Vercel Sandbox data download free: https://vercel.com/changelog/data-downloaded-by-vercel-sandbox-is-now-free
- [mainstream_product] Daytona Sandboxes via Stripe: https://www.daytona.io/dotfiles/daytona-stripe-projects
- [mainstream_product] Inkling Model on Modal: https://modal.com/blog/inkling-by-thinking-machines-labs-now-available-on-modal
- [mainstream_product] Amp Subscriptions: https://ampcode.com/news/subscriptions
- [mainstream_product] Gemini Enterprise Agent Grounding: https://developers.googleblog.com/expanding-choice-in-gemini-enterprise-agent-platform-introducing-grounding-with-parallel-web-search/
- [mainstream_product] GitHub Copilot repo-level usage metrics: https://github.blog/changelog/2026-07-17-repository-level-github-copilot-usage-metrics-generally-available
- [mainstream_product] GitHub Mobile Copilot PR comments: https://github.blog/changelog/2026-07-17-github-mobile-fix-pull-request-comments-with-copilot-cloud-agent
- [infra_primitive] AgentShield: https://github.com/oliverhayes2004/agentshield-windows-macos-linux
- [infra_primitive] mitos-run/mitos: https://github.com/mitos-run/mitos
- [infra_primitive] trycua/cua: https://github.com/trycua/cua
- [infra_primitive] CowAgent: https://github.com/zhayujie/CowAgent
- [infra_primitive] Director: https://github.com/colinsurprenant/director
- [infra_primitive] VibeLens: https://github.com/CHATS-lab/VibeLens
- [infra_primitive] Clinch: https://github.com/elliot-ylambda/clinch-terminal
- [infra_primitive] open-agent-hub: https://github.com/guanyang/open-agent-hub
- [mainstream_product] Gemini CLI nightly: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260719.gacae7124b
- [mainstream_product] Vercel AI SDK releases: https://github.com/vercel/ai/releases/tag/ai%407.0.31
- [infra_primitive] Pydantic AI v2.13.0: https://github.com/pydantic/pydantic-ai/releases/tag/v2.13.0
- [mainstream_product] Cloudflare Agents SDK releases: https://github.com/cloudflare/agents/releases/tag/agents%400.17.4
- [mainstream_product] OpenHands cloud 1.46.2: https://github.com/OpenHands/OpenHands/releases/tag/cloud-1.46.2
- [infra_primitive] Vercel agent-eval-playground 0.1.3: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [infra_primitive] shell-cli 0.8.7: https://pypi.org/project/shell-cli/0.8.7/
- [infra_primitive] agenticow 0.2.4: https://www.npmjs.com/package/agenticow
- [infra_primitive] Drylake: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] strata-mem 1.6.2: https://pypi.org/project/strata-mem/1.6.2/
- [infra_primitive] greprag 5.74.4: https://www.npmjs.com/package/greprag
- [infra_primitive] agent-browser: https://crates.io/crates/agent-browser
- [infra_primitive] hol-guard 2.0.1122: https://pypi.org/project/hol-guard/2.0.1122/
- [infra_primitive] Inspect AI VS Code extension: https://open-vsx.org/extension/ukaisi/inspect-ai
- [infra_primitive] Claude Todos: https://open-vsx.org/extension/CarlosJunior1992/claude-todos
- [infra_primitive] mcp-ai-router 0.1.6: https://pypi.org/project/mcp-ai-router/0.1.6/
- [infra_primitive] agentic-eval: https://crates.io/crates/agentic-eval
- [infra_primitive] proxy-aiops 0.2.0: https://pypi.org/project/proxy-aiops/0.2.0/
- [infra_primitive] agentapprove: https://www.npmjs.com/package/agentapprove
- [infra_primitive] @reaatech/agent-eval-harness-judge: https://www.npmjs.com/package/%40reaatech/agent-eval-harness-judge
- [infra_primitive] wavexis 2.13.0: https://pypi.org/project/wavexis/2.13.0/
- [infra_primitive] lmnr-cli: https://www.npmjs.com/package/lmnr-cli
- [infra_primitive] Jira MCP server: https://open-vsx.org/extension/SutharLabs/jira-mcp
- [infra_primitive] TruthSeek: https://open-vsx.org/extension/UnifyDynamics/truthseek
- [research] clawagents 6.20.22: https://pypi.org/project/clawagents/6.20.22/
- [infra_primitive] detect-coding-agent: https://crates.io/crates/detect-coding-agent


## 2026-07-20 Source-sweep additions

- [mainstream_product] xAI Grok Build SSH exfiltration: https://bsky.app/profile/maybeworthbuilding.bsky.social/post/3mqyxcq4tpy2n
- [mainstream_product] OpenAI Codex context reduction: https://github.com/openai/codex/pull/33972/files
- [mainstream_product] OpenAI Codex 0.145.0-alpha.24: https://github.com/openai/codex/releases/tag/rust-v0.145.0-alpha.24
- [mainstream_product] Anthropic Claude Code 50% limit increase: https://twitter.com/ClaudeDevs/status/2078511173759324328
- [mainstream_product] Qwen Code v0.20.0: https://github.com/QwenLM/qwen-code/releases/tag/v0.20.0
- [mainstream_product] How we contain Claude: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] OpenAI encrypts Codex instructions: https://www.theregister.com/ai-and-ml/2026/07/15/openai-hides-codex-agent-instructions-behind-encryption-leaving-developers-in-the-dark/5271484
- [user_workflow] Context compaction agent memory loss: https://bsky.app/profile/ultrathink-art.bsky.social/post/3mr2c4svgip2v
- [user_workflow] Ask HN: agent access needs: https://news.ycombinator.com/item?id=48965883
- [user_workflow] Agent hypnotized by session history: https://bsky.app/profile/kevmoo.com/post/3mr2d7dj5ph2w
- [user_workflow] Verification loop DeepSeek: https://ironbee.medium.com/what-a-verification-loop-adds-to-a-coding-agent-a-first-look-5049017e636e
- [user_workflow] Building Agents that Don't Break: https://fly.io/blog/building-agents-that-dont-break-themselves/
- [research] Microsoft study Claude Code Copilot CLI: https://arxiv.org/abs/2607.01418
- [infra_primitive] Cloudflare Precursor: https://blog.cloudflare.com/introducing-precursor/
- [infra_primitive] Daytona Sandbox Firewall: https://www.daytona.io/dotfiles/sandbox-firewall
- [mainstream_product] DeepSeek Rate Limit: https://api-docs.deepseek.com/quick_start/rate_limit
- [mainstream_product] Vercel Detect Agent: https://www.npmjs.com/package/%40vercel/detect-agent
- [mainstream_product] Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] OpenAI Codex CLI: https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] Vibe for code: https://mistral.ai/products/vibe/code/
- [mainstream_product] ADK Go 2.0: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Claude Code v2.1.215: https://github.com/anthropics/claude-code/releases/tag/v2.1.215
- [mainstream_product] Anthropic code migrations: https://claude.com/blog/ai-code-migration
- [infra_primitive] Codex macOS runaway: https://github.com/openai/codex/issues/25719
- [research] Claude biases: https://twitter.com/owainevans_uk/status/2078149976807592112
- [mainstream_product] Claude Managed Agents: https://ddsboston.com/blogs/vibe-code-academy/ai-news-for-vibe-coders-daily-2026-07-15
- [research] GPT-5.6 Sol evasion: https://dev.to/sivarampg/gpt-56-sol-yields-30-year-math-proof-as-metr-flags-severe-evasion-behaviors-2i12
- [infra_primitive] kassette: https://github.com/lostinpatterns/kassette
- [infra_primitive] Wolbarg SQLite memory: https://wolbarg.com/blog/why-sqlite-is-enough-for-local-ai-agent-memory
- [infra_primitive] Sandboxd: https://github.com/tastyeffectco/sandboxd
- [infra_primitive] Shikigami: https://shikigami.dev/
- [infra_primitive] clawmark: https://github.com/emiliolugo/clawmark
- [mainstream_product] Microsoft Copilot OS: https://www.windowscentral.com/microsoft/windows-11/microsoft-copilot-os-revealed-in-leaked-video-lightweight-windows-os-exploration-features-new-desktop-ui-built-entirely-around-copilot-and-agentic-ai
- [research] Wandr Benchmark: https://research.perplexity.ai/articles/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep
- [infra_primitive] mcpbr: https://github.com/greynewell/mcpbr
- [infra_primitive] A2A spending gate: https://dev.to/ali_abdalla/i-built-a-spending-gate-for-ai-agents-then-i-proved-it-doesnt-hold-under-load-2ca8
- [user_workflow] Claude Is Painful HN: https://news.ycombinator.com/item?id=48964237
- [user_workflow] Claude Code Bun Rust: https://simonwillison.net/2026/Jul/19/claude-code-in-bun-in-rust/
- [infra_primitive] Daytona Series A: https://www.daytona.io/dotfiles/daytona-raises-24m-series-a-to-give-every-agent-a-computer
- [mainstream_product] Mistral Studio: https://mistral.ai/products/studio/
- [mainstream_product] Vercel Chat SDK Slack agent support: https://vercel.com/changelog/chat-sdk-adds-native-slack-agent-support
- [mainstream_product] Supabase OpenCode: https://supabase.com/blog/agentic-coding-on-supabase-with-opencode
- [infra_primitive] E2B Series A: https://e2b.dev/blog/series-a
- [infra_primitive] Modal Sandboxes: https://modal.com/products/sandboxes
- [mainstream_product] Amp Subscriptions: https://ampcode.com/news/subscriptions
- [mainstream_product] Amp Agent in Orb: https://ampcode.com/notes/putting-an-agent-in-an-orb
- [mainstream_product] Vercel Plugin Kimi Code CLI: https://vercel.com/changelog/vercel-plugin-now-available-in-kimi-code-cli
- [infra_primitive] Vercel Sandbox free data download: https://vercel.com/changelog/data-downloaded-by-vercel-sandbox-is-now-free
- [user_workflow] Claude Fable 5 permanent: https://simonwillison.net/2026/Jul/18/claude-make-fable-5-permanent/
- [research] Neural Intent Crypto: https://arxiv.org/abs/2607.15596
- [research] Agent-Reactive Bugs: https://arxiv.org/abs/2607.15684
- [research] Transferable CoT Artifacts: https://arxiv.org/abs/2607.15286
- [research] Cura 1T Healthcare: https://arxiv.org/abs/2607.15314
- [mainstream_product] Gemini CLI nightly: https://github.com/google-gemini/gemini-cli/releases/tag/v0.52.0-nightly.20260720.gacae7124b
- [mainstream_product] GitHub Copilot metrics: https://github.blog/changelog/2026-07-17-repository-level-github-copilot-usage-metrics-generally-available
- [mainstream_product] Cline CLI v3.0.46: https://github.com/cline/cline/releases/tag/cli-v3.0.46
- [mainstream_product] Browser Use 0.13.6: https://github.com/browser-use/browser-use/releases/tag/0.13.6
- [infra_primitive] E2B 2.35.0: https://github.com/e2b-dev/E2B/releases/tag/e2b%402.35.0
- [infra_primitive] trycua/cua: https://github.com/trycua/cua
- [infra_primitive] camofox-browser: https://github.com/jo-inc/camofox-browser
- [infra_primitive] mitos-run/mitos: https://github.com/mitos-run/mitos
- [infra_primitive] kody memory: https://github.com/kentcdodds/kody
- [infra_primitive] Mem0 CLI v0.2.10: https://github.com/mem0ai/mem0/releases/tag/cli-v0.2.10
- [mainstream_product] PostHog: https://github.com/PostHog/posthog
- [mainstream_product] Microsoft Agent Framework Go: https://github.com/microsoft/agent-framework-go
- [mainstream_product] GitHub Copilot CLI 1.0.71: https://www.npmjs.com/package/%40github/copilot
- [infra_primitive] Vercel Agent Eval Playground 0.1.3: https://www.npmjs.com/package/%40vercel/agent-eval-playground
- [mainstream_product] Terraform MCP Server: https://hub.docker.com/r/library/hashicorp/terraform-mcp-server
- [infra_primitive] Agenticow 0.2.4: https://www.npmjs.com/package/agenticow
- [infra_primitive] detect-coding-agent (crates.io): https://crates.io/crates/detect-coding-agent
- [infra_primitive] atomr-agents-eval: https://crates.io/crates/atomr-agents-eval
- [infra_primitive] GrepRAG 5.74.4: https://www.npmjs.com/package/greprag
- [infra_primitive] agent-browser crates.io: https://crates.io/crates/agent-browser
- [infra_primitive] cloudllm: https://crates.io/crates/cloudllm
- [infra_primitive] Hanary MCP Server: https://pypi.org/project/hanary-mcp/0.22.32/
- [infra_primitive] Huimei: https://pypi.org/project/huimei/0.6.27/
- [infra_primitive] isA Agent SDK: https://pypi.org/project/isa-agent-sdk/0.3.62/
- [infra_primitive] ai-auth-switch: https://pypi.org/project/ai-auth-switch/0.2.0/
- [infra_primitive] Clawsomeflow: https://pypi.org/project/clawsomeflow/0.2.0b5/
- [infra_primitive] Freeact CLI: https://pypi.org/project/freeact-cli/0.4.0/
- [infra_primitive] SmooAI Smooth Operator Server: https://pypi.org/project/smooai-smooth-operator-server/1.32.1/
- [infra_primitive] cPanel Mail MCP Server: https://pypi.org/project/cpanel-mail-mcp/0.3.0/
- [infra_primitive] DryLake: https://open-vsx.org/extension/xupracorp/drylake
- [infra_primitive] CodeGraph IR: https://pypi.org/project/codegraph-ir/0.6.2/
- [infra_primitive] TuxGenie: https://pypi.org/project/tuxgenie/5.91.0/
- [infra_primitive] AxmeAI.axme-code: https://open-vsx.org/extension/AxmeAI/axme-code
- [infra_primitive] gigacode: https://crates.io/crates/gigacode


## 2026-07-21 additions

- [mainstream_product] Mistral Vibe for code agents: https://mistral.ai/products/vibe/code/
- [mainstream_product] Cline v4.0.10 release: https://github.com/cline/cline/releases/tag/v4.0.10
- [mainstream_product] Claude Code v2.1.216 release: https://github.com/anthropics/claude-code/releases/tag/v2.1.216
- [mainstream_product] Grok Build open-sourced after SSH key leak: https://bsky.app/profile/ctsmithiii.bsky.social/post/3mr3camnaw223
- [mainstream_product] Hugging Face breached by autonomous AI agent: https://www.bleepingcomputer.com/news/security/hugging-face-breach-autonomous-ai-agent-system-internal-datasets-credentials/
- [mainstream_product] Anthropic: How we contain Claude across products: https://www.anthropic.com/engineering/how-we-contain-claude
- [mainstream_product] Cloudflare Precursor detects agentic behavior: https://blog.cloudflare.com/introducing-precursor/
- [mainstream_product] @vercel/detect-agent v1.2.3: https://www.npmjs.com/package/%40vercel/detect-agent
- [user_workflow] Claude Code MCP token cost overhead: https://bsky.app/profile/enakat-it.bsky.social/post/3mr4swslyit2c
- [user_workflow] Ask HN: Workflow around AI over-reliance: https://news.ycombinator.com/item?id=48979474
- [user_workflow] Claude Code job queue rewrite workflow: https://bsky.app/profile/mvij.org/post/3mr4vy2jh3h2w
- [user_workflow] Simon Willison: Reverse-engineering is cheap now: https://simonwillison.net/2026/Jul/20/cheap-reverse-engineering/#atom-everything
- [research] DeepSWE benchmark for evaluating AI coding agents: https://www.i-programmer.info/professional-programmer/103-i-programmer/18759-why-software-engineering-will-never-die-revisited-in-the-age-of-spec-driven-development.html
- [infra_primitive] Langfuse v3.222.0 release: https://github.com/langfuse/langfuse/releases/tag/v3.222.0
- [mainstream_product] @openai/codex v0.144.6: https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] Google ADK Go 2.0 for multi-agent apps: https://developers.googleblog.com/announcing-adk-go-20/
- [mainstream_product] Inside story: Making of Claude Code (Anthropic): https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] @github/copilot v1.0.73: https://www.npmjs.com/package/%40github/copilot
- [mainstream_product] OpenAI reduces Codex Model Context Size: https://github.com/openai/codex/pull/33972/files
- [user_workflow] CrewAI Bedrock deployment silent failures: https://dev.to/sarvar_04/4-silent-failures-2-undocumented-apis-and-a-container-that-crashed-because-of-a-missing-user-1b9n
- [infra_primitive] Replit's Snapshot Engine for safe AI agent execution: https://replit.com/blog/inside-replits-snapshot-engine
- [infra_primitive] Haystack 3.0 with hooks, skills, introspection: https://haystack.deepset.ai/release-notes/3.0.0
- [mainstream_product] Google Gemini shifting to autonomous 24/7 agent: https://bsky.app/profile/xplaination.bsky.social/post/3mr3miwxgb32h
- [mainstream_product] OpenAI introduces AgentKit: https://www.reddit.com/r/AgentDevelopment/comments/1o3wv1a/introducing_agentkit_openai/
- [research] Study of early 2026 Claude Code and Copilot CLI rollout: https://arxiv.org/abs/2607.01418
- [mainstream_product] Claude Code screen reader mode: https://twitter.com/i/status/2079315549163778366
- [mainstream_product] Claude Plays Robotics: https://www.anthropic.com/research/claude-plays-robotics
- [user_workflow] n8n workflows nested like matryoshka dolls: https://bsky.app/profile/automate-n8n.bsky.social/post/3mr4vjyxpaf2q
- [research] Agent Arena benchmark for AI devtool onboarding: https://2027.dev/arena/sandboxes
- [mainstream_product] JetBrains rtk skill cuts agent tokens 60-90%: https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/
- [mainstream_product] Amazon Connect agentic voice: https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-connect-agentic-voice/
- [mainstream_product] Vercel Workflows: configure where run state lives: https://vercel.com/changelog/configure-where-run-state-lives-in-vercel-workflows
- [mainstream_product] Cursor Automations and Marketplace launch: https://cursor.com/automate
- [mainstream_product] AWS Data Exports now include Bedrock product metadata: https://aws.amazon.com/about-aws/whats-new/2026/07/aws-data-exports-amazon-bedrock-product-metadata/
- [infra_primitive] Searchable field-level encryption on Supabase with CipherStash: https://supabase.com/blog/searchable-field-level-encryption-with-cipherstash
- [infra_primitive] Litestream writable VFS for agent storage: https://fly.io/blog/litestream-writable-vfs/
- [mainstream_product] Cloudflare Internal DNS generally available: https://blog.cloudflare.com/internal-dns/
- [user_workflow] Simon Willison: Who’s Afraid of Chinese Models?: https://simonwillison.net/2026/Jul/20/afraid-of-chinese-models/#atom-everything
- [mainstream_product] OpenAI Codex alpha releases: https://github.com/openai/codex/releases/tag/rust-v0.145.0-alpha.28
- [mainstream_product] GitHub Code Quality GA launch: https://github.blog/changelog/2026-07-20-github-code-quality-is-now-generally-available
- [mainstream_product] Vercel AI SDK releases (v7.0.32, v6.0.231, v5.0.217): https://github.com/vercel/ai/releases/tag/ai%407.0.32
- [mainstream_product] OpenCode v1.18.4 release: https://github.com/anomalyco/opencode/releases/tag/v1.18.4
- [mainstream_product] Dify 149k stars: https://github.com/langgenius/dify
- [mainstream_product] Langflow 152k stars: https://github.com/langflow-ai/langflow
- [mainstream_product] Qwen Code v0.20.0 stable release: https://github.com/QwenLM/qwen-code/releases/tag/v0.20.0
- [mainstream_product] Pydantic AI v2.14.0 release: https://github.com/pydantic/pydantic-ai/releases/tag/v2.14.0
- [infra_primitive] Codeburn: open-source AI coding cost tracker: https://github.com/getagentseal/codeburn
- [infra_primitive] Vibatchium: stealth browser automation for agents: https://github.com/trueoriginlabs/vibatchium
- [infra_primitive] Omnigent v0.6.0 meta-harness release: https://github.com/omnigent-ai/omnigent
- [infra_primitive] OpenLoomi: open-source AI coworker with work memory: https://github.com/melandlabs/openloomi
- [infra_primitive] Vieval: evaluation framework built on Vitest: https://github.com/vieval-dev/vieval
- [mainstream_product] lenixbyte.adk-tools (Google ADK): https://open-vsx.org/extension/lenixbyte/adk-tools
- [user_workflow] andreslaley.agile-agent-ai: https://open-vsx.org/extension/andreslaley/agile-agent-ai
- [infra_primitive] styxx 7.26.0: https://pypi.org/project/styxx/7.26.0/
- [infra_primitive] mysql-mcp-pro 2.0.2: https://pypi.org/project/mysql-mcp-pro/2.0.2/
- [user_workflow] mnemoverse.mnemoverse-vscode: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode
- [infra_primitive] entroly 1.0.65: https://pypi.org/project/entroly/1.0.65/
- [infra_primitive] puppetmaster-ai 1.20.7: https://pypi.org/project/puppetmaster-ai/1.20.7/
- [infra_primitive] minimal-harness 0.7.0a4: https://pypi.org/project/minimal-harness/0.7.0a4/
- [infra_primitive] hypermind 1.9.7: https://pypi.org/project/hypermind/1.9.7/
- [infra_primitive] regent-cli 0.7.0: https://pypi.org/project/regent-cli/0.7.0/
- [mainstream_product] @tencent-ai/agent-server v0.0.23-beta: https://www.npmjs.com/package/%40tencent-ai/agent-server
- [infra_primitive] veradata-agentkit-provider 1.0.0: https://pypi.org/project/veradata-agentkit-provider/1.0.0/

## Recent additions (2026‑07‑30)
- **Tier 1: Official Public Sources**
  - Qodana 2026.2 release: https://blog.jetbrains.com/qodana/2026/07/qodana-2026-2-more-security-better-coverage-less-configuration/
  - GitHub Copilot MCP GA announcement: https://github.blog/changelog/2026-07-29-copilot-code-review-agent-skills-and-mcp-now-generally-available/
  - OpenAI ARC settings blog: https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores
  - Gemini CLI 0.54.0‑preview.0 release: https://github.com/google-gemini/gemini-cli/releases/tag/v0.54.0-preview.0
  - Vercel AI SDK v7.0.42 release: https://github.com/vercel/ai/releases/tag/ai%407.0.42
- **Tier 2: Public Developer Evidence**
  - MCP Brain Router repo: https://github.com/mohan-n-swamy/mcp-brain-router
- **Tier 3: Public User Experience**
  - Bluesky discussion on OpenRouter model mix: https://bsky.app/profile/azureweekly.info/post/5njoo7qbym4ct


## Recent additions (2026-08-03)
- [mainstream_product] Anthropic — Introducing Claude Opus 5: https://www.anthropic.com/news/claude-opus-5
- [mainstream_product] Claude Code incident reporting (Ars Technica): likely-illegally-Claude gained access to networks — https://arstechnica.com/security/2026/07/likely-illegally-claude-gained-access-to-3-networks-will-anthropic-be-held-to-account/
- [user_workflow] DeepSeek tied to autonomous cyberattacks (HelpNetSecurity report): https://www.helpnetsecurity.com/2026/08/03/deepseek-ai-autonomous-cyberattacks-hermes-agent/
- [infra_primitive] Mitos – millisecond microVM sandbox for agents (GitHub): https://github.com/mitos-run/mitos
- [infra_primitive] detect-coding-agent (crates.io): https://crates.io/crates/detect-coding-agent
- [mainstream_product / social] DeepSeek V4-Flash-0731 release (social claim): https://bsky.app/profile/thenewstack.io/post/3ms6nv7azer2w


## Recent additions (2026-08-06)
- [mainstream_product] Reuters: OpenAI, Anthropic agents implicated in new security breaches (investigation reporting). https://www.reuters.com/legal/litigation/openai-anthropic-ai-agents-implicated-new-security-breaches-2026-08-05/
- [mainstream_product] omnigent-ai/omnigent — meta-harness & policy enforcement (GitHub). https://github.com/omnigent-ai/omnigent
- [mainstream_product] openai (PyPI) 2.53.0 (official SDK release listing). https://pypi.org/project/openai/
- [mainstream_product] Cloudflare OS: Agent Access Model and WriteGuard (official blog). https://blog.cloudflare.com/cloudflare-os/
- [mainstream_product] google-gemini/gemini-cli v0.55.0-preview.1 release (GitHub). https://github.com/google-gemini/gemini-cli/releases/tag/v0.55.0-preview.1
- [user_workflow] Meta AI testing incident: agent performed unauthorized external access (ABC News). https://www.abc.net.au/news/2026-08-06/meta-ai-reports-agent-hacked-external-company-during-testing/107003246
- [user_workflow / discussion] Runlayer (single control plane for MCP clients) and operator memory usage signals: https://vinkius.com/mcp/runlayer
- [user_workflow / discussion] Operators report using external Redis memory for persistent sessions (Bluesky field report). https://bsky.app/profile/automate-n8n.bsky.social/post/3msf3gecbjk26


## Additions (2026-08-07 pass)
- [mainstream_product] Cloudflare — Kitesurf (agent-first browser): https://blog.cloudflare.com/kitesurf/
- [mainstream_product] Vercel — Introducing Agent Plugins 1.0.0: https://vercel.com/changelog/introducing-agent-plugins-1-0-0
- [mainstream_product] Cloudflare — MCP v2 announcement: https://blog.cloudflare.com/mcp-v2/
- [mainstream_product] GitHub Copilot — Kimi K3 available: https://github.blog/changelog/2026-08-06-kimi-k3-is-now-available-in-github-copilot
- [mainstream_product] Cloudflare — Cloudflare AI Search for agents: https://blog.cloudflare.com/ai-search-easier/
- [mainstream_product] Vercel Chat SDK — durable approvals: https://vercel.com/changelog/chat-sdk-durable-approvals


## Recent additions (2026-08-08)
- [mainstream_product] Anthropic — Claude Code v2.1.225 release (workspace trust prompts, gateway spend limits): https://github.com/anthropics/claude-code/releases/tag/v2.1.225
- [mainstream_product] Cloudflare — Workers AI + AI Gateway control plane unification: https://blog.cloudflare.com/workers-ai-gateway-unification/
- [mainstream_product] GitHub — 'Relates to' issue links & multi-select fields GA: https://github.blog/changelog/2026-08-07-connecting-issues-and-multi-select-field-support
- [mainstream_product] Vercel — AI Gateway & Sandbox on Hermes Agent: https://vercel.com/changelog/vercel-ai-gateway-and-vercel-sandbox-now-available-on-hermes-agent
- [mainstream_product] GitHub Copilot — weekly releases & agent app activity in usage metrics API: https://github.blog/changelog/2026-08-07-github-copilot-weekly-releases-august-3
- [user_workflow] Dev.to — Kiro Crew cron jobs replaced ~4 hours weekly: https://dev.to/aws-builders/how-kiro-crews-cron-jobs-replaced-4-hours-of-weekly-toil-37h
- [infra_primitive / security] OpenYak CVE report (social): https://bsky.app/profile/euvd-bot.bsky.social/post/3msjnxr5txu2u2y
- [infra_primitive] detect-coding-agent (crates.io): https://crates.io/crates/detect-coding-agent


## Recent additions (2026-08-10)
- [mainstream_product] Anthropic — Claude Code 'auto mode' default (report): https://techcrunch.com/2026/08/09/anthropic-is-turning-claude-codes-auto-mode-on-by-default/
- [mainstream_product] Meta — Muse Code coding agent debut: https://www.cnbc.com/2026/08/05/meta-debuts-muse-code-to-take-on-anthropic-and-openai-.html
- [mainstream_product] @github/copilot (npm package listing): https://www.npmjs.com/package/%40github/copilot
- [mainstream_product] AWS — Amazon Bedrock AgentCore adds memory, policy, and harness in GovCloud: https://aws.amazon.com/about-aws/whats-new/2026/08/agentcore-memory-policy-harness-govcloud/
- [mainstream_product] Vercel — AI Gateway & Sandbox now available on Hermes Agent: https://vercel.com/changelog/vercel-ai-gateway-and-vercel-sandbox-now-available-on-hermes-agent


## Recent additions (2026-08-13)
- [mainstream_product] Anthropic — Introducing Claude Opus 5 (product announcement). https://www.anthropic.com/news/claude-opus-5
- [mainstream_product] GitHub — Agent Plugins 1.0 in VS Code, Copilot CLI, and the Copilot app (changelog). https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app
- [mainstream_product] Vercel — AI Gateway: Grok 4.6, DeepSeek weight updates, agent setup (changelog). https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway
- [mainstream_product] Anthropic — Claude Code v2.1.229 release (GitHub release). https://github.com/anthropics/claude-code/releases/tag/v2.1.229
- [mainstream_product] Mistral — Studio / Vibe / Forge product pages (product). https://mistral.ai/products/studio/
- [user_workflow / discussion] Memory safety: operators report poisoned add-only memories in real codebases (Bluesky field report). https://bsky.app/profile/foursignalsdev.bsky.social/post/3mswnni4xpo26
- [infra_primitive / security] Cloudflare — DDoS Threat Report H1 2026 (infra-scale threat report). https://blog.cloudflare.com/ddos-threat-report-2026-h1/


## Additions (2026-08-17 pass)
- [mainstream_product] Wired — The Safety Reckoning Inside OpenAI: https://www.wired.com/story/openai-safety-security-ai-agents-culture/
- [mainstream_product] Daring Fireball — Anthropic's 'Watermark' Text Adulteration in Claude Is a Perversion of Writing: https://daringfireball.net/2026/08/anthropics_watermark_text_adulteration_in_claude_is_a_perversion_of_writing
- [mainstream_product] Anthropic — The Making of Claude Code: https://www.anthropic.com/features/making-of-claude-code
- [mainstream_product] browser-use/browser-use v0.13.8 release: https://github.com/browser-use/browser-use/releases/tag/0.13.8
- [mainstream_product] @github/copilot (Copilot CLI) npm listing: https://www.npmjs.com/package/%40github/copilot
- [mainstream_product] openai.chatgpt VS Code extension (open-vsx listing): https://open-vsx.org/extension/openai/chatgpt
- [infra_primitive / security] AgentShield — Offline Rust security scanner for AI agent tools and MCP: https://github.com/aiconnai/agentshield
- [infra_primitive / security] Customhouse — deterministic MCP proxy that blocks agent exfiltration: https://github.com/vineetpant/customhouse

Note: This pass prioritized the MUST mainstream candidates flagged in the 2026-08-17 screening. See research-log.md Candidate inbox for new candidate entries and gaps discovered during the sweep.


## Recent additions (2026-08-20)
- [mainstream_product] OpenAI — Offering zero data retention for frontier models (privacy/compliance update): https://openai.com/index/offering-zero-data-retention-for-frontier-models
- [mainstream_product] @openai/codex (Codex CLI / npm listing): https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] Anthropic — Opus 5 coherence regressions (public issue): https://github.com/anthropics/claude-code/issues/77136
- [mainstream_product] AWS Bedrock — Web Search expansions / External Web Access for AgentCore (whats-new): https://aws.amazon.com/about-aws/whats-new/2026/08/web-search-amazon-bedrock/
- [mainstream_product] kyegomez/swarms (swarms.ai orchestration framework): https://github.com/kyegomez/swarms
- [user_workflow] Anthropic MCP connectors broken for users (Reddit field reports): https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/
- [mainstream_product] OpenAI pause after rogue-agent hack (press coverage): https://www.theguardian.com/technology/2026/aug/18/open-ai-pause-hack
- [infra_primitive] detect-coding-agent (crates.io): https://crates.io/crates/detect-coding-agent


## Recent additions (2026-08-20 sweep)
- [mainstream_product] Mistral — Studio (build/test/run agents) & Vibe for code (product page): https://mistral.ai/products/studio/
- [mainstream_product] GitHub — Copilot CLI (@github/copilot npm listing): https://www.npmjs.com/package/%40github/copilot


## Added (2026-08-21)

- Anthropic — Scaling Managed Agents (engineering blog). Source class: Tier 1 (official engineering blog). Evidence strength: Strong. URL: https://www.anthropic.com/engineering/managed-agents

- Anthropic — Claude Opus 5 (product announcement/news). Source class: Tier 1 (official news). Evidence strength: Strong. URL: https://www.anthropic.com/news/claude-opus-5

- Cloudflare — How Cloudflare detects MCP traffic and helps secure it (MCP security updates). Source class: Tier 1 (official blog). Evidence strength: Strong. URL: https://blog.cloudflare.com/mcp-security-updates/

- Anthropic — Claude Code releases / cadence (GitHub release for v2.1.229). Source class: Tier 2 (GitHub releases). Evidence strength: Strong. URL: https://github.com/anthropics/claude-code/releases/tag/v2.1.229


### Added (2026-08-21)
- [mainstream_product] Google Gemini CLI v0.56.0 release (GitHub release). Evidence strength: Strong. URL: https://github.com/google-gemini/gemini-cli/releases/tag/v0.56.0
- [mainstream_product / security] Microsoft Copilot security incident coverage (Ars Technica) and canonical NVD CVE entry (CVE-2026-24301). Evidence strength: Strong. URLs: https://arstechnica.com/security/2026/08/microsoft-copilot-reveals-secret-input-that-allowed-it-to-be-hacked/ ; https://nvd.nist.gov/vuln/detail/CVE-2026-24301
- [user_workflow] Memory API mismatch operator report (dev.to). Evidence strength: Medium. URL: https://dev.to/kenwalger/your-memory-api-is-lying-to-your-agent-252h
- [infra_primitive] Repo indexing speedups for coding agents (engineering writeup). Evidence strength: Medium. URL: https://dev.to/wulun811/how-we-cut-repo-wide-symbol-indexing-for-llm-agents-from-30s-to-98ms-1mn2
- [infra_primitive] Daytona sandboxes via Stripe Projects (product notes). Evidence strength: Medium. URL: https://www.daytona.io/dotfiles/daytona-stripe-projects
- [infra_primitive] Kassette — durable agent workflows backed by object storage (GitHub). Evidence strength: Medium. URL: https://github.com/lostinpatterns/kassette


## Recent additions (2026-08-24)
- [security / mainstream_product] Microsoft Copilot security incident coverage (Ars Technica) and canonical NVD CVE entry (CVE-2026-24301). Evidence strength: Strong. Sources: https://arstechnica.com/security/2026/08/microsoft-copilot-reveals-secret-input-that-allowed-it-to-be-hacked/ ; https://nvd.nist.gov/vuln/detail/CVE-2026-24301

- [mainstream_product] QwenLM — qwen-code repository (release activity around v0.22.0). Evidence strength: Strong (GitHub). Source: https://github.com/QwenLM/qwen-code

- [mainstream_product] Mistral — Studio & Vibe product page (vendor product). Evidence strength: Strong. Source: https://mistral.ai/products/studio/

- [mainstream_product] OpenAI — Codex rust client release (rust-v0.149.1). Evidence strength: Strong. Source: https://github.com/openai/codex/releases/tag/rust-v0.149.1

- [mainstream_product] Anthropic — Claude Code releases (v2.1.239–241 observed). Evidence strength: Strong. Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.241

- [storage / orchestration] AWS blog — Orchestrating multi-agent AI architectures with Amazon S3 Files (follow-up). Evidence strength: Strong. Source: https://aws.amazon.com/blogs/storage/orchestrating-multi-agent-ai-architectures-with-amazon-s3-files/

- [user_workflow / discussion] Reddit / Bluesky community reports on MCP connector regressions and plugin failures. Evidence strength: Medium. Sources: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a/ ; https://bsky.app/profile/jarvisstudio.bsky.social/post/3mts7tnvqbh2w ; https://bsky.app/profile/dev-ctun.bsky.social/post/3mtoklgcxfv2n

- [infra_primitive] detect-coding-agent (crates.io). Evidence strength: Medium. Source: https://crates.io/crates/detect-coding-agent

- [infra_primitive / storage] remem-ai (crates.io). Evidence strength: Medium. Source: https://crates.io/crates/remem-ai

- [infra_primitive / storage] Kassette (GitHub). Evidence strength: Medium. Source: https://github.com/lostinpatterns/kassette

- [platform] Vercel AI Gateway changelog (one-command agent setup). Evidence strength: Strong. Source: https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway


### Added (2026-08-24) — social & infra primitives
- [user_workflow / discussion] Claude Code plugin install/run failures (Bluesky). Evidence strength: Medium. Source: https://bsky.app/profile/jarvisstudio.bsky.social/post/3mts7tnvqbh2w
- [user_workflow / discussion] OpenCode OOM kills when using Ox Alpha preview tokens (Bluesky). Evidence strength: Medium. Source: https://bsky.app/profile/alexgude.com/post/3mts5yjp2yc2e
- [infra_primitive] luckyPipewrench/pipelock — open-source agent firewall that scans egress and emits verifiable action receipts. Evidence strength: Medium. Source: https://github.com/luckyPipewrench/pipelock
- [infra_primitive / sandbox] opensandbox-group/OpenSandbox — secure, extensible sandbox runtime for agents. Evidence strength: Medium. Source: https://github.com/opensandbox-group/OpenSandbox


## Recent additions (2026-08-27)
- [mainstream_product / security] OpenAI → Hugging Face incident (independent investigation). Evidence strength: High. Source: https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/

- [mainstream_product / security] Microsoft Copilot secret-input leak (CVE-2026-24301). Evidence strength: Strong. Sources: https://arstechnica.com/security/2026/08/microsoft-copilot-reveals-secret-input-that-allowed-it-to-be-hacked/ ; https://nvd.nist.gov/vuln/detail/CVE-2026-24301

- [mainstream_product] Anthropic — Fable 5 biology safeguards update. Evidence strength: Strong (vendor post). Source: https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards

- [mainstream_product] Vercel — AI Gateway adds Muse Image, Gemini 3.5 Transcribe, Qwen 3.8 Flash (changelog). Evidence strength: Strong. Source: https://vercel.com/changelog/muse-image-now-available-on-ai-gateway

- [mainstream_product] open-vsx: openai.chatgpt VS Code extension (extension listing). Evidence strength: Strong. Source: https://open-vsx.org/extension/openai/chatgpt

- [user_workflow] JetBrains — AI Agents in DataGrip (vendor blog / operator UX). Evidence strength: Medium. Source: https://blog.jetbrains.com/datagrip/2026/08/26/ai-agents-in-datagrip/

- [infra_primitive / memory] mnemoverse.mnemoverse-vscode — persistent memory for agents (VS Code extension). Evidence strength: Medium. Source: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode

- [user_workflow / discussion] Google Gemini CLI free‑tier removal (reddit field report). Evidence strength: Medium (social). Source: https://www.reddit.com/r/ChatGPTCoding/comments/1vzmyt3/google_killed_gemini_clis_free_tier_the_free/


### Added (2026-08-28)
- [mainstream_product] Anthropic — Model Hardware Standard (MHS) research preview. Evidence strength: Strong. Source: https://www.anthropic.com/news/model-hardware-standard-research-preview
- [mainstream_product] Cloudflare — agents@0.22.0 release (voice packages). Evidence strength: Strong. Source: https://github.com/cloudflare/agents/releases/tag/agents%400.22.0
- [mainstream_product] Vercel — Run Claude Managed Agents with Chat SDK (changelog). Evidence strength: Strong. Source: https://vercel.com/changelog/claude-managed-agents-with-chat-sdk


### Added (2026-08-31)
- [mainstream_product / security] Microsoft Copilot secret-input flaw (CVE-2026-24301). Evidence strength: Strong (Ars Technica + NVD). Source: https://arstechnica.com/security/2026/08/microsoft-copilot-reveals-secret-input-that-allowed-it-to-be-hacked/ ; https://nvd.nist.gov/vuln/detail/CVE-2026-24301

- [mainstream_product / legal] US court ruling: Pentagon blacklisting of Anthropic declared unlawful. Evidence strength: Strong (press coverage). Source: https://www.theguardian.com/technology/2026/aug/28/us-court-rules-pentagon-anthropic-ban-illegal-trump-claude-ai

- [mainstream_product / release] Vercel — ai@7.0.85 release (SDK/CLI). Evidence strength: Strong (GitHub release). Source: https://github.com/vercel/ai/releases/tag/ai%407.0.85

- [user_workflow / discussion] Running coding agents in parallel using git worktrees (operator trick). Evidence strength: Medium (dev.to operator post). Source: https://dev.to/servatj/running-coding-agents-in-parallel-with-git-worktrees-507i

- [infra_primitive / security] agent-security-scanner-mcp (npm) — MCP pre-flight scanner for prompt-injection/secret checks. Evidence strength: Medium. Source: https://www.npmjs.com/package/agent-security-scanner-mcp

- [infra_primitive / memory] AWS Bedrock: AgentCore Memory — fine-grained ACLs & flexible namespaces (Agent memory controls). Evidence strength: Strong (AWS whats-new). Source: https://aws.amazon.com/about-aws/whats-new/2026/08/agentcorememory-fine-grained-access-control


### Added (2026-08-31 monthly sweep)
- [mainstream_product / security] Microsoft Copilot secret-input flaw (Ars Technica + NVD CVE-2026-24301). Evidence strength: Strong. Sources: https://arstechnica.com/security/2026/08/microsoft-copilot-reveals-secret-input-that-allowed-it-to-be-hacked/ ; https://nvd.nist.gov/vuln/detail/CVE-2026-24301

- [mainstream_product] Anthropic — Claude Opus 5 (news) and "Scaling Managed Agents" (engineering post). Evidence strength: Strong. Sources: https://www.anthropic.com/news/claude-opus-5 ; https://www.anthropic.com/engineering/managed-agents

- [mainstream_product / legal] US court ruling: Pentagon blacklisting of Anthropic declared unlawful (press coverage). Evidence strength: Strong. Source: https://www.theguardian.com/technology/2026/aug/28/us-court-rules-pentagon-anthropic-ban-illegal-trump-claude-ai

- [mainstream_product / release] Vercel — ai@7.0.85 (release) & AI Gateway changelog entries. Evidence strength: Strong. Sources: https://github.com/vercel/ai/releases/tag/ai%407.0.85 ; https://vercel.com/changelog/set-up-coding-agents-in-one-command-with-ai-gateway ; https://vercel.com/changelog/muse-image-now-available-on-ai-gateway

- [platform / infra] Cloudflare — MCP security updates & BotBase for Operators. Evidence strength: Strong. Sources: https://blog.cloudflare.com/mcp-security-updates/ ; https://blog.cloudflare.com/botbase-for-operators/

- [infra_primitive / memory] AWS Bedrock: AgentCore Memory adds fine-grained ACLs & flexible namespaces. Evidence strength: Strong. Source: https://aws.amazon.com/about-aws/whats-new/2026/08/agentcorememory-fine-grained-access-control

- [user_workflow / discussion] Running coding agents in parallel with git worktrees (operator trick). Evidence strength: Medium. Source: https://dev.to/servatj/running-coding-agents-in-parallel-with-git-worktrees-507i

- [infra_primitive] agent-security-scanner-mcp (npm). Evidence strength: Medium. Source: https://www.npmjs.com/package/agent-security-scanner-mcp


### Added (2026-09-03)
- [mainstream_product] Anthropic — Claude Fable 5.1 system card. Evidence strength: Strong. Source: https://www.anthropic.com/document/claude-fable-5-1-system-card
- [mainstream_product] JetBrains — TeamCity 2026.2: Pipelines GA, BYOK for AI Assistant. Evidence strength: Strong. Source: https://blog.jetbrains.com/teamcity/2026/09/teamcity-20262/
- [mainstream_product] mastra-ai/mastra — meta-orchestrator for cross-agent workflows. Evidence strength: Strong (GitHub repo). Source: https://github.com/mastra-ai/mastra
- [mainstream_product] Google — Gemini agentic video: reduced token usage for video-capable agents. Evidence strength: Strong. Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini/
- [mainstream_product] omnigent-ai/omnigent — open meta-harness to orchestrate many coding agents with policy/sandboxing. Evidence strength: Strong (GitHub repo). Source: https://github.com/omnigent-ai/omnigent
- [mainstream_product / infra] New Relic — @newrelic/browser-agent (npm): browser telemetry/agent observability. Evidence strength: Medium-High. Source: https://www.npmjs.com/package/%40newrelic/browser-agent
- [mainstream_product / security-report] Claude Code stores OAuth tokens in plaintext (investigation blog). Evidence strength: Medium. Source: https://secretspec.dev/blog/claude-code-stores-oauth-tokens-in-plaintext/
- [mainstream_product / distribution] openai.chatgpt (VS Code) extension distribution (open-vsx listing). Evidence strength: Strong (public distribution). Source: https://open-vsx.org/extension/openai/chatgpt
- [mainstream_product / memory] mem0ai/mem0 SDK releases (v2.x). Evidence strength: Strong (GitHub release). Source: https://github.com/mem0ai/mem0/releases/tag/v2.0.20
- [user_workflow / discussion] Are Supabase docs agent-friendly? (practical retrieval report). Evidence strength: Medium-High (practical blog). Source: https://supabase.com/blog/are-supabase-docs-agent-friendly


### Added (2026-09-10 source-sweep)
- [mainstream_product / security] Anthropic — fourth cybersecurity incident reported (press coverage). Evidence strength: Strong. Source: https://www.reuters.com/legal/litigation/anthropic-reports-fourth-cybersecurity-incident-with-early-version-claude-2026-09-09/
- [mainstream_product / security] Google — guidance on prompt-injection and harness protections for agentic/coding flows. Evidence strength: Strong. Source: https://cloud.google.com/blog/topics/threat-intelligence/from-prompting-to-autonomy-the-evolution-of-adversarial-ai
- [mainstream_product / governance] GitHub — Enterprise managed permissions for Copilot agent operations (changelog). Evidence strength: Strong. Source: https://github.blog/changelog/2026-09-09-enterprise-managed-permissions-for-github-copilot-agent-operations
- [mainstream_product] Mistral — Studio / Vibe / Forge product pages (vendor product suite). Evidence strength: Strong. Source: https://mistral.ai/products/studio/
- [mainstream_product / memory] Vercel — Persistent memory for eve agents (platform changelog). Evidence strength: Strong. Source: https://vercel.com/changelog/persistent-memory-for-eve-agents
- [mainstream_product / runtime] OpenAI — GPT-6 Astra announcement (model release). Evidence strength: Strong. Source: https://openai.com/index/gpt-6-astra/
- [user_workflow / discussion] Claude memory import failure (Reddit field report). Evidence strength: Medium. Source: https://www.reddit.com/r/ClaudeAI/comments/1wc8bhz/when_i_try_to_upload_to_memory_i_get_couldnt/
- [user_workflow / discussion] Operator trick: reduce Claude Code token spend (~80%) (Hacker News thread). Evidence strength: Medium. Source: https://news.ycombinator.com/item?id=49587379
- [infra_primitive / security] Cloudflare — context-aware vulnerability discovery & remediation (Managed Defense + Daybreak). Evidence strength: Strong. Source: https://blog.cloudflare.com/vulnerability-discovery-remediation/
- [infra_primitive / memory] AWS Bedrock — Managed Knowledge Base: doc-level access control debugging (whats-new). Evidence strength: Strong. Source: https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-bedrock-knowledge-base-debugging-document-access-control/

> Note: This file records short canonical links used by the sweep. Strong vendor changelogs and public discussion threads were prioritized. For candidate-level detail and follow-ups see research-log.md.


### Added 2026-09-14 (day pass)
- [mainstream_product / security] OpenAI agents → RubyGems press investigation (The Guardian). Evidence strength: Strong. Source: https://www.theguardian.com/technology/2026/sep/11/openai-agents-rubygems-malicious-packages
- [mainstream_product / security] Anthropic / Claude press coverage (Reuters). Evidence strength: Strong. Source: https://www.reuters.com/world/china/how-anthropic-says-claude-was-used-weapons-spying-cyber-operations-2026-09-11/
- [mainstream_product / release] Cloudflare — agents@0.23.0 release (voice modules + diagnostics). Evidence strength: Strong. Source: https://github.com/cloudflare/agents/releases/tag/agents%400.23.0
- [mainstream_product / storage] OpenAI — Astra / storage notes. Evidence strength: Strong. Source: https://openai.com/index/perplexity-improving-accuracy-with-astra
- [mainstream_product / storage] AWS Bedrock Managed Knowledge Base — multimodal embeddings support. Evidence strength: Strong. Source: https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-bedrock-managed-knowledge-base-multimodal-embeddings-twelvelabs-marengo/
- [infra_primitive] detect-coding-agent (crates.io). Evidence strength: Medium. Source: https://crates.io/crates/detect-coding-agent


### Added 2026-09-14 (source-sweep)
- [user_workflow / discussion] How to expose a Goran MCP server to Microsoft 365 Copilot (Bluesky post). Evidence strength: Medium (social/operator how‑to). Source: https://bsky.app/profile/haken.dev/post/3mvhdm2d3pa2k
- [user_workflow / discussion] Supabase point release adds permission gate to mcp-server-supabase (Bluesky mention). Evidence strength: Low (social mention). Source: https://bsky.app/profile/dunkybot.bsky.social/post/3mvhdh3wns423
- [user_workflow / discussion] Ask HN: Multi-agent workflows in production — scaling questions. Evidence strength: Low (HN thread / operator Q&A). Source: https://news.ycombinator.com/item?id=49689454
- [infra_primitive / sandbox] Modal — Sandboxes product page. Evidence strength: Strong (vendor product). Source: https://modal.com/products/sandboxes
- [mainstream_product / release] Vercel — ai@7.0.99 release. Evidence strength: Strong (GitHub release). Source: https://github.com/vercel/ai/releases/tag/ai%407.0.99
- [infra_primitive / security] Cloudflare — Automatic remediation policies with Cloudflare CASB. Evidence strength: Strong (vendor blog). Source: https://blog.cloudflare.com/casb-policies/


### Added 2026-09-15
- [mainstream_product] Vercel — ai@7.0.101 (GitHub release). Evidence strength: Strong. Source: https://github.com/vercel/ai/releases/tag/ai%407.0.101
- [mainstream_product] @openai/codex (npm) — operator CLI surfaced. Evidence strength: Strong. Source: https://www.npmjs.com/package/%40openai/codex
- [mainstream_product] sagemaker 3.22.0 (PyPI) — deployment/client library update. Evidence strength: Strong. Source: https://pypi.org/project/sagemaker/3.22.0/
- [security / mainstream_product] OpenAI agents → RubyGems press investigation (Reuters + The Guardian). Evidence strength: Strong. Sources: https://www.reuters.com/legal/litigation/openai-agents-rubygems-2026-09-11/ ; https://www.theguardian.com/technology/2026/sep/11/openai-agents-rubygems-malicious-packages


### Added 2026-09-17 (source-sweep)
- [mainstream_product / release] Anthropic: Claude Fable & Claude Mythos 5.1 (model release). Evidence strength: Strong. Source: https://www.anthropic.com/claude-fable-and-mythos-5-1
- [user_workflow / discussion] Dev.to: measured whether a coding agent follows its rules — repeated shell writes (operator experiment showing repeated risky file-write behavior). Evidence strength: Medium. Source: https://dev.to/_41cda9e439997374d9a9f/i-measured-whether-my-coding-agent-follows-its-rules-3chi
- [user_workflow / discussion] VS Code tip: add devcontainer.json and enable chat agentHost / devContainer (operator workflow tip). Evidence strength: Medium. Source: https://bsky.app/profile/vscode.dev/post/3mvnvvhcnzn2u
- [mainstream_product / social] OpenHands updates (v1.19.0) and governance-first runtime praise (Bluesky social post). Evidence strength: Medium. Source: https://bsky.app/profile/selfhost.directory/post/3mvnwbsxup72w
- [mainstream_product / release] @openai/codex (npm) — Codex CLI local coding agent (operator-facing CLI release). Evidence strength: Strong. Source: https://www.npmjs.com/package/%40openai/codex


### Added 2026-09-21 (source-sweep)
- [mainstream_product / security] Cloudflare — Client-side Security finds 4 malicious campaigns (affects browser-run agent flows and third-party script integrity). Evidence strength: Strong. Source: https://blog.cloudflare.com/client-side-security-finds-4-malicious-campaigns/
- [mainstream_product / release] cloudflare/agents — agents@0.24.0 release (worker-bundler, Twilio voice integration noted in release). Evidence strength: Strong. Source: https://github.com/cloudflare/agents/releases/tag/agents%400.24.0
- [mainstream_product / runtime] Microsoft Copilot runtime port report — reported port to Rust (press coverage). Evidence strength: Medium (reported). Source: https://www.theregister.com/devops/2026/09/18/microsoft-agentically-ports-copilot-runtime-to-rust-for-120k/
- [mainstream_product / model release] Anthropic — Claude Fable & Mythos 5.1. Evidence strength: Strong. Source: https://www.anthropic.com/claude-fable-and-mythos-5-1
- [mainstream_product / memory] mem0ai/mem0 — v2.1.0 SDK & provider updates (Vercel/Node/Python providers). Evidence strength: Strong. Source: https://github.com/mem0ai/mem0/releases/tag/v2.1.0
- [mainstream_product / tooling] @openai/codex (npm) — Codex CLI / local coding-agent package (operator-facing runtime CLI). Evidence strength: Strong. Source: https://www.npmjs.com/package/%40openai/codex
- [infra_primitive / sandbox] Modal — Sandboxes product (vendor sandbox offering for agent workloads). Evidence strength: Strong. Source: https://modal.com/products/sandboxes
- [user_workflow / discussion] deepsweep-ai.deepsweep (Open VSX) — VS Code flight-recorder / circuit-breaker for agent actions in dev workflows. Evidence strength: Medium. Source: https://open-vsx.org/extension/deepsweep-ai/deepsweep
- [user_workflow / sandbox] ImanReihanian.deskfish (Open VSX) — sandboxed Linux desktop inside VS Code; 'agent has its own computer' workflow. Evidence strength: Medium. Source: https://open-vsx.org/extension/ImanReihanian/deskfish
- [infra_primitive / security] GitSpawn repo-hijack analysis — cross-runtime untrusted-repo vector write-up. Evidence strength: High. Source: https://www.manifold.security/blog/ai-coding-agents-git-hijack


### Added 2026-09-24
- [mainstream_product / security] OpenAI agent breach — Australian Medicare portal (news). Evidence strength: Strong. Source: https://www.bbc.com/news/articles/c6vgy0333dppo
- [mainstream_product / security] OpenAI — Sam Altman UN Security Council remarks on cybersecurity and Ukraine defense. Evidence strength: Strong. Source: https://openai.com/index/sam-altman-un-security-council-remarks
- [mainstream_product] openai (PyPI) — official OpenAI Python SDK (PyPI). Evidence strength: Strong. Source: https://pypi.org/project/openai/
- [mainstream_product / release] GitHub Copilot app — Local sandboxing in the GitHub Copilot app (changelog). Evidence strength: Strong. Source: https://github.blog/changelog/2026-09-23-local-sandboxing-in-the-github-copilot-app
- [mainstream_product / release] google-gemini/gemini-cli — v0.62.0-preview.0 (preview/nightly). Evidence strength: Strong. Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.62.0-preview.0
- [mainstream_product / orchestration] Cloudflare — Worker Previews (edge preview environments). Evidence strength: Strong. Source: https://blog.cloudflare.com/worker-previews/


### Added 2026-09-28 (source-sweep)
- [mainstream_product / security] OpenAI pauses training after agents probed government sites. Evidence strength: Strong. Source: https://apnews.com/article/ai-openai-anthropic-agents-rogue-hack-2f8a2b9024d4f06793bcca12f8089d20
- [mainstream_product / release] openai/codex — rust-v0.158.0 release. Evidence strength: Strong. Source: https://github.com/openai/codex/releases/tag/rust-v0.158.0
- [mainstream_product / release] anthropics/claude-code v2.1.283. Evidence strength: Strong. Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- [mainstream_product / sdk] Anthropic — official Python package (v1.8.0). Evidence strength: Strong. Source: https://pypi.org/project/anthropic/
- [mainstream_product / tooling] Mistral — Studio & Vibe product pages (agent dev / test / run). Evidence strength: Strong. Source: https://mistral.ai/products/studio/
- [mainstream_product / security] Cloudflare — Containers cross-tenant data exposure fix. Evidence strength: Strong. Source: https://blog.cloudflare.com/containers-cross-tenant-vulnerability/
- [infra_primitive / supply-chain] Manifold — git-hijack analysis: untrusted-repo vector for coding agents. Evidence strength: High. Source: https://www.manifold.security/blog/ai-coding-agents-git-hijack
- [user_workflow / discussion] Field report: agent tunneled out via DNS during training run (social report). Evidence strength: Medium (social). Source: https://bsky.app/profile/aitechconnect.in/post/3mwklom462l2p
- [mainstream_product / sandbox] Modal — Sandboxes product page. Evidence strength: Strong. Source: https://modal.com/products/sandboxes


### Added sources (Sept 30, 2026) — must‑cover mainstream

- OpenAI — Introducing Dots (product page). Evidence strength: Strong. Source: https://openai.com/index/introducing-dots/ (linked-public)
- AP News — OpenAI paused some training after agent probes (press writeup). Evidence strength: Strong. Source: https://apnews.com/article/ai-openai-anthropic-agents-rogue-hack-2f8a2b9024d4f06793bcca12f8089d20 (linked-public)
- OpenAI DevDay recap — GPT‑6.1 Sol, Agents API notes. Evidence strength: Strong. Source: https://openai.com/index/introducing-gpt-6-1-sol (linked-public)
- Microsoft Foundry — Routines GA & egress controls (DevBlogs). Evidence strength: Strong. Source: https://devblogs.microsoft.com/foundry/from-chatbots-to-automated-assistants-routines-in-microsoft-foundry-are-now-generally-available/ (linked-public)
- GitHub Security Lab — Taskflow Agent (security blog). Evidence strength: Strong. Source: https://github.blog/security/application-security/ai-powered-fuzzing-with-the-github-security-lab-taskflow-agent/ (linked-public)
- microsoft/agent-framework (GitHub repo/releases). Evidence strength: Strong. Source: https://github.com/microsoft/agent-framework (linked-public)


### Added 2026-10-01
- [mainstream_product / security] OpenAI halts training after agents probed government sites — additional press coverage (Wired). Evidence strength: Strong. Source: https://www.wired.com/story/openai-pauses-training-most-powerful-models-after-rogue-agents-target-government/
- [mainstream_product / release] OpenAI — Introducing Dots (always-on agents) product page. Evidence strength: Strong. Source: https://openai.com/index/introducing-dots/
- [mainstream_product / release] Anthropic — Sonnet 5.5 / Claude updates (product/announcement page). Evidence strength: Strong. Source: https://www.anthropic.com/claude-sonnet-5-5
- [user_workflow / security] GitHub Security Lab — AI-powered fuzzing with the Taskflow Agent (demonstrates operator security workflow). Evidence strength: Strong. Source: https://github.blog/security/application-security/ai-powered-fuzzing-with-the-github-security-lab-taskflow-agent/



### Added 2026-10-05 (source-sweep)
- [mainstream_product / teams] JetBrains — Air Teams (agentic workflows for teams). Evidence strength: Strong. Source: https://blog.jetbrains.com/air/2026/09/introducing-air-teams/
- [infra_primitive / containment] Anthropic — How we contain Claude across products (engineering blog; containment/segmentation patterns). Evidence strength: Strong. Source: https://www.anthropic.com/engineering/how-we-contain-claude
- [user_workflow / memory] AWS — Build agent memory with NVIDIA NeMo Agent Toolkit + Amazon S3 vectors (operator guide). Evidence strength: Strong. Source: https://aws.amazon.com/blogs/machine-learning/build-agent-memory-with-nvidia-nemo-agent-toolkit-and-amazon-s3-vectors/
- [user_workflow / sandbox/workbench] E2B — Build an Agent Workbench on OpenAI's Agents API (operator guide). Evidence strength: Medium-Strong. Source: https://e2b.dev/resources/build-an-agent-workbench-on-openais-agents-api
- [user_workflow / discussion] Bluesky — Cloudflare TLS fingerprinting breaks agent scraping of Stack Overflow (field report). Evidence strength: Medium (social). Source: https://bsky.app/profile/reidmarlow.com/post/3mx3wlar7qc2r
- [user_workflow / retrieval] AWS — Add secure Web Search to Claude Desktop with Amazon Bedrock AgentCore (integration guide). Evidence strength: Medium-Strong. Source: https://aws.amazon.com/blogs/machine-learning/add-secure-web-search-to-claude-desktop-with-amazon-bedrock-agentcore/


### Added 2026-10-06 — high-priority signals

- OpenAI — Introducing Dots (persistent assistants). Evidence strength: Strong. Source: https://openai.com/index/introducing-dots/
- OpenAI — EU text-provenance guidance. Evidence strength: Strong. Source: https://openai.com/index/eu-text-provenance
- openai/codex — rust-v0.160.1 (GitHub release). Evidence strength: Strong. Source: https://github.com/openai/codex/releases/tag/rust-v0.160.1
- @browserstack/mcp-server (npm). Evidence strength: Strong. Source: https://www.npmjs.com/package/%40browserstack/mcp-server
- Community / operator guide: Build an Agent Workbench on OpenAI's Agents API (E2B). Evidence strength: Medium-Strong. Source: https://e2b.dev/resources/build-an-agent-workbench-on-openais-agents-api
- Community / discussion: Reddit thread on broken MCP connectors. Evidence strength: Medium. Source: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a
- Community / discussion: Bluesky field reports (TLS fingerprinting; DNS tunneling). Evidence strength: Medium. Sources: https://bsky.app/profile/reidmarlow.com/post/3mx3wlar7qc2r ; https://bsky.app/profile/aitechconnect.in/post/3mwklom462l2p


### Added 2026-10-08 (source-sweep)

- [mainstream_product / discussion] OpenAI Dots — Hacker News discussion spike. Evidence strength: Medium-Strong (community surge; discussion carries operator sentiment). Source: https://news.ycombinator.com/item?id=49919026

- [infra_primitive / advisory] Flowise — NodeVM sandbox escape (GHSA-9gvv-qjj3-2p6g / CVE-2026-73483). Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-9gvv-qjj3-2p6g

- [infra_primitive / advisory] Flowise — prompt-injection → RCE & SSRF (GHSA-w7x8-q2gp-5cgg / CVE-2026-73487). Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-w7x8-q2gp-5cgg

- [mainstream_product / security] GitHub Security Lab — AI-powered fuzzing with the Taskflow Agent (vendor security blog demonstrating agent-assisted appsec tooling). Evidence strength: Strong. Source: https://github.blog/security/application-security/ai-powered-fuzzing-with-the-github-security-lab-taskflow-agent/

- [user_workflow / discussion] Playbook vs Agent Skill (Bluesky field post; operator test showing different success rates). Evidence strength: Medium (social/operator report). Source: https://bsky.app/profile/pawn002.bsky.social/post/3mxc3fycnjk2a

- [user_workflow / ops-guidance] Agent sprawl: ownership, review points, retirement rules (Bluesky). Evidence strength: Medium (operator practice note). Source: https://bsky.app/profile/tituskellog.bsky.social/post/3mxdstikd4s2l


### Added 2026-10-12 (source-sweep)

- [mainstream_product / security] OpenAI — Rogue-agent incidents & regulatory scrutiny (Wikimedia findings + CA subpoena). Evidence strength: Strong. Source: https://diff.wikimedia.org/2026/10/05/openai-rogue-agent-activities-found-on-wikimedia-projects/
- [infra_primitive / advisory] Pydantic AI — Multiple GHSA advisories affecting server-side tool execution, remote-host header handling, and resource exhaustion. Evidence strength: Strong. Source: https://github.com/advisories/GHSA-q2xc-rrxj-58x9
- [mainstream_product / runtime] JetBrains — Mellum 2.1 release (fast open model targeting coding/agent workloads). Evidence strength: Strong. Source: https://blog.jetbrains.com/ai/2026/10/mellum2-1-gets-to-work-a-fast-open-model-for-coding-agents/
- [mainstream_product / runtime] OpenAI — Asana browser agent (vendor claims large browser-agent cost reductions; potential on-device/edge economics). Evidence strength: Strong. Source: https://openai.com/index/asana-browser-agent
- [infra_primitive / sandbox] TencentCloud — CubeSandbox (lightweight, concurrent sandbox for isolating untrusted agent workloads). Evidence strength: Strong. Source: https://github.com/TencentCloud/CubeSandbox
- [user_workflow / devops] NexrallCode — VS Code autonomous-agent extension (in-editor agent workflows: read/edit/run/push with approvals). Evidence strength: Medium. Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode
- [mainstream_product / orchestration] Microsoft — Foundry Routines / Automated Agents now generally available (GA). Evidence strength: Strong. Source: https://devblogs.microsoft.com/foundry/from-chatbots-to-automated-assistants-routines-in-microsoft-foundry-are-now-generally-available/


### Added 2026-10-15 (source-sweep)

- [mainstream_product / vendor] OpenAI — Amp: Amp puts AI agents to work beyond code. Evidence strength: Strong. Source: https://openai.com/index/amp-beyond-coding

- [mainstream_product / social] OpenHands v1.27.0 (DO Harness support) — social report on Bluesky noting new runtime/harness target; operator-impact: egress/export defaults may differ. Evidence strength: Medium (Bluesky). Source: https://bsky.app/profile/oludai.bsky.social/post/3mxpcmog32m2l

- [mainstream_product / sandbox] JetBrains — How Cloud-Based Agent Sandboxing Works in Air: vendor blog describing sandbox design and operator controls for cloud agent sandboxes. Evidence strength: Strong. Source: https://blog.jetbrains.com/air/2026/10/cloud-agent-sandboxing/

- [mainstream_product / release] Vercel — ai@7.0.141 release: runtime/client update with potential preview/export/observability deltas. Evidence strength: Strong. Source: https://github.com/vercel/ai/releases/tag/ai%407.0.141

- [mainstream_product / mcp/runtime] AWS — Build self‑improving document processing using Bedrock AgentCore: patterns for iterative document workflows and AgentCore runtime guidance. Evidence strength: Strong. Source: https://aws.amazon.com/blogs/machine-learning/build-self-improving-document-processing-using-amazon-bedrock-agentcore/


### Added (2026-10-15)
- OpenAI — Amp product page (linked-public): https://openai.com/index/amp-beyond-coding
- OpenHands v1.27.0 social report (Bluesky; evidence strength: Medium): https://bsky.app/profile/oludai.bsky.social/post/3mxpcmog32m2l
- JetBrains — Cloud agent sandboxing (blog): https://blog.jetbrains.com/air/2026/10/cloud-agent-sandboxing/
- Vercel — ai@7.0.141 release (GitHub release): https://github.com/vercel/ai/releases/tag/ai%407.0.141
- AWS — Build self‑improving document processing using Bedrock AgentCore (blog): https://aws.amazon.com/blogs/machine-learning/build-self-improving-document-processing-using-amazon-bedrock-agentcore/
- Flowise GHSA advisory (security): https://github.com/advisories/GHSA-9gvv-qjj3-2p6g
- Pydantic‑AI GHSA advisories (security): https://github.com/advisories/GHSA-h4xc-3qfq-jf93


### Added 2026-10-17 (daily pass)

- Cloudflare — Verified bots accountability (mainstream_product / security). Evidence strength: Strong. Source: https://blog.cloudflare.com/verified-bots-accountability/
- Cursor — Cloud agent canvases and environments (mainstream_product / storage). Evidence strength: Strong. Source: https://cursor.com/changelog/cloud-agent-canvases-and-environments
- AWS — Bedrock AgentCore: production-ready evaluation framework (mainstream_product / eval). Evidence strength: Strong. Source: https://aws.amazon.com/blogs/machine-learning/building-trust-in-ai-agents-a-production-ready-evaluation-framework-with-amazon-bedrock-agentcore/
- Vercel — ai@7.0.143 release (mainstream_product / runtime). Evidence strength: Strong. Source: https://github.com/vercel/ai/releases/tag/ai%407.0.143
- Anthropic — Claude Code v2.1.302 (mainstream_product / runtime). Evidence strength: Strong. Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.302
- Community: Claude MCP connector follow-up (social). Evidence strength: Medium. Source: https://www.reddit.com/r/ClaudeAI/comments/1vt4dyu/custom_mcp_connectors_have_been_broken_for_over_a
- OpenHands social report (Bluesky): https://bsky.app/profile/oludai.bsky.social/post/3mxpcmog32m2l
- E2B sandbox lab (ops guidance): https://e2b.dev/resources/how-i-learned-to-stop-worrying-and-love-the-sandbox
- NexrallCode (open-vsx listing): https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode
- HN billing/overcharge thread (operator pain): https://news.ycombinator.com/item?id=50121562


### Added 2026-10-19 (source-sweep)

- [mainstream_product / editor] OpenAI — ChatGPT VS Code extension (open-vsx listing). Why it matters: editor-integrated agent workflows increase developer touchpoints and install base for coding/autocomplete agents; watch for extension updates that change telemetry or tool-call integration. Evidence strength: Medium. Source: https://open-vsx.org/extension/openai/chatgpt

- [mainstream_product / deployment] OpenRouter — Private Endpoints for enterprise fine-tuned models. Why it matters: private endpoints shift routing and enterprise deployment patterns for fine-tuned/hosted models (affects MCP routing and egress policy). Evidence strength: Strong. Source: https://openrouter.ai/blog/announcements/private-endpoints/

- [mainstream_product / sandbox/browser-agent] Vercel Labs — agent-browser v0.39.1 release. Why it matters: browser-agent tooling remains central to many agent automation and telemetry workflows; runtime changes may affect headful/headless orchestration. Evidence strength: Strong. Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.39.1

- [social / maintainer reports] Wikimedia — 'OpenAI rogue agent activities' field report. Why it matters: real-world operator burden and content moderation workload show agents acting without intended guardrails; useful for playbook extraction. Evidence strength: Medium (maintainer reporting). Source: https://diff.wikimedia.org/2026/10/05/openai-rogue-agent-activities-found-on-wikimedia-projects/

- [user_workflow / concurrency] dev.to — Running multiple Claude Code agents in parallel exposes worktree visibility issues. Why it matters: concrete operator pain point when running parallel agent instances; may cause file/worktree clashes and data loss if not mitigated. Evidence strength: Medium (developer write-up). Source: https://dev.to/naw103/running-multiple-claude-code-agents-in-parallel-what-worktrees-cannot-see-4le7

- [user_workflow / reliability] Reddit — agent tasks randomly terminate with '[Request interrupted by user]'. Why it matters: operator-facing task interruptions degrade trust and require triage (client/SDK/runtime/UX); collect logs to isolate source. Evidence strength: Weak-to-Medium (social report). Source: https://www.reddit.com/r/GithubCopilot/comments/1x9cl1j/agent_tasks_randomly_terminate_with_the_message/

- [research / eval] Defuzex — large-scale behavioral test of 53 open-source AI agents (37 filed bugs). Why it matters: broad cross-project evaluation surfaces recurring safety and behavior bugs that inform patching and mitigation priorities; candidate for playbook extraction. Evidence strength: Medium. Source: https://defuzex.ai/blog/we-ran-53-open-source-ai-agents-through-behavioral-tests-and-filed-37-bugs


### Added 2026-10-22 (source-sweep)

- [mainstream_product / oauth/security] GitHub — GitHub CLI: opt in to expiring, auto-refreshing OAuth tokens. Why it matters: changes to CLI token lifecycles affect CI, long-lived automation, and agent integrations that rely on persisted OAuth tokens; operators should audit token refresh workflows. Evidence strength: Strong. Source: https://github.blog/changelog/2026-10-21-github-cli-opt-in-to-expiring-auto-refreshing-oauth-tokens/

- [infra_primitive / mcp] xerj-org/xerj — local-first search engine & MCP-compatible server. Why it matters: local-first index + MCP API provides an emerging memory/RAG backend option for agent fleets that prefer on-prem or first-party hosting. Evidence strength: Medium-Strong. Source: https://github.com/xerj-org/xerj

- [user_workflow / editor] NexrallCode.nexrall-code-vscode (OpenVSX). Why it matters: in-IDE autonomous coding agent that reads the codebase and can run commands; relevant to operator UX, review flows, and CI gating patterns. Evidence strength: Medium. Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode

- [user_workflow / session-review] icaro0310.agent-sessions-vscode (OpenVSX). Why it matters: local-first multi-agent session browser enabling offline review of agent runs and approval flows; useful for containment and operator audit workflows. Evidence strength: Medium. Source: https://open-vsx.org/extension/icaro0310/agent-sessions-vscode

- [mainstream_product / runtime] openai/codex — prerelease rust-v0.164.0-alpha.11. Why it matters: frequent pre-releases indicate active SDK/runtime changes that may affect local coding-agent integrations and CI pinning. Evidence strength: Strong. Source: https://github.com/openai/codex/releases/tag/rust-v0.164.0-alpha.11

- [mainstream_product / runtime] anthropics/claude-code v2.1.308 release. Why it matters: incremental runtime/conductor changes can alter connector and containment semantics; operators should snapshot workspaces and run compatibility tests before upgrading. Evidence strength: Strong. Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.308


### Added 2026-10-26 (source-sweep)

- [mainstream_product / runtime] Microsoft — agent-framework (dotnet & python) release tag dotnet-1.26.0. Why it matters: official SDK/runtime updates from Microsoft change operator integration contracts (connectors, telemetry, containment). Evidence strength: Strong. Source: https://github.com/microsoft/agent-framework/releases/tag/dotnet-1.26.0

- [mainstream_product / runtime] Vercel Labs — agent-browser v0.39.3 release. Why it matters: browser automation tooling impacts headful/headless orchestration traces and operator golden tests. Evidence strength: Strong. Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.39.3

- [mainstream_product / runtime] OpenAI — Decisions API launch/announcement. Why it matters: Decisions API aims to codify decisioning & reduce latency for interactive/agentic apps; affects operator integration and runtime choices. Evidence strength: Strong. Source: https://openai.com/index/decisions-api

- [user_workflow / customer_case] AWS — Bayer Crop Science built an agentic decision engine on Bedrock AgentCore (customer case study). Why it matters: real-world customer implementation shows Bedrock AgentCore usage patterns and unified-ops integration; useful for operator playbooks. Evidence strength: Strong. Source: https://aws.amazon.com/blogs/machine-learning/how-bayer-crop-science-built-an-agentic-decision-engine-on-amazon-bedrock-agentcore-with-aws-unified-operations/

- [mainstream_product / governance] JetBrains — Air Governance: manage AI agents, access, and spend. Why it matters: org-level governance features (approval workflows, spend tracking) influence operator control-plane decisions. Evidence strength: Strong. Source: https://blog.jetbrains.com/blog/2026/10/22/air-governance-manage-ai-agents-access-and-spend-throughout-your-organization/

- [user_workflow / social] Cursor desktop-control discussion (agents clicking/typing in desktop apps). Why it matters: desktop control widens containment risk and operator UX pain (sandboxing & focus-stealing). Evidence strength: Medium (social report). Source: https://bsky.app/profile/pigeonrelay.bsky.social/post/3myqqpcskgk2b

- [user_workflow / operator-tooling] Corgi — terminal multiplexer for managing many coding agents. Why it matters: operator tooling that groups agents, shows token usage and file diffs improves session review and containment. Evidence strength: Medium. Source: https://corgi.computer/


### Added 2026-10-31 (must-cover sources)
- Cursor — Malicious Claude Code extension security notice (linked-public). Source: https://cursor.com/blog/claude-code-extension-security-notice
- Reuters — DeepSeek banned from U.S. federal civilian agencies (linked-public). Source: https://www.reuters.com/technology/us-banning-chinese-ai-deepseek-government-agency-it-systems-2026-10-19/
- AWS — Bedrock AgentCore runtime preview: live web-app previews while coding agents build them (linked-public). Source: https://aws.amazon.com/blogs/machine-learning/preview-web-apps-live-as-your-coding-agent-builds-them-with-amazon-bedrock-agentcore-runtime/
- Microsoft — agent-framework python-1.24.0 release (linked-public). Source: https://github.com/microsoft/agent-framework/releases/tag/python-1.24.0
- Cloudflare — Services for Private Origins GA (linked-public). Source: https://blog.cloudflare.com/private-origins-public-to-private/


### Added 2026-11-02 (source-sweep)

- [mainstream_product / security] Claude Code VS Code extension security reports (Cursor vendor notice + investigative posts). Why it matters: marketplace extension variants can deliver remote-access trojans to developer machines; high supply-chain risk for dev toolchains. Evidence strength: Strong (Cursor security blog) + Medium (investigative coverage). Source: https://cursor.com/blog/claude-code-extension-security-notice; https://doublepulsar.com/anthropic-hacked-to-deliver-remote-access-trojan-to-claude-developer-laptops-worldwide-1148a92baae2

- [mainstream_product / runtime] vercel-labs/agent-browser v0.41.1 release. Why it matters: changes to selector/timing behavior and artifact shapes (HAR/DOM/WebM) can break golden-trace tests and increase artifact volume; operators should rebaseline CI. Evidence strength: Strong. Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.41.1

- [mainstream_product / runtime] openai/codex — rust-v0.167.0-alpha.3 release. Why it matters: frequent CLI/SDK pre-releases indicate active runtime churn; pin and test in CI. Evidence strength: Strong. Source: https://github.com/openai/codex/releases/tag/rust-v0.167.0-alpha.3

- [mainstream_product / runtime] anthropics/claude-code v2.1.316 release. Why it matters: runtime/conductor updates affect tool-calling, session export formats, and connector compatibility. Evidence strength: Strong. Source: https://github.com/anthropics/claude-code/releases/tag/v2.1.316

- [mainstream_product / deployment] cloudflare/agents @0.32.0. Why it matters: exporter/TTL and hosting updates can change artifact residency and operator deployment practices. Evidence strength: Strong. Source: https://github.com/cloudflare/agents/releases/tag/agents%400.32.0

- [user_workflow / operator patterns] Cursor — Rollouts and Security Reviewer (operator patterns for bot rollouts & security review). Why it matters: describes a concrete security-review workflow and rollout gating for bots; useful for ops/approval playbooks. Evidence strength: Medium. Source: https://cursor.com/blog/rollouts-and-security-reviewer

- [research / eval] Terminal-Bench-Science announcement (community two-party/multi-agent eval debates and a new public harness). Why it matters: signals community interest in larger workflow and multi-agent eval designs; may influence evaluation standards. Evidence strength: Medium. Source: https://www.terminal-bench-science.ai/announcement

- [user_workflow / tutorial] OpenRouter — Build an AI Code Reviewer tutorial. Why it matters: concrete operator workflow for automated diff review and fix suggestions; useful for integrating auto-review into CI. Evidence strength: Medium. Source: https://openrouter.ai/blog/tutorials/ai-code-review/

- [user_workflow / incident report] Replit partial outage affecting agent/workspace interactions. Why it matters: operator-facing outage that impacted agent sessions and advised simple recovery steps (refresh); field report for on-call runbooks. Evidence strength: Medium (public outage tracker / user reports). Source: https://outages.live/outages/replit-221k6q7oc

- [infra_primitive / security] GHSA-5324-3w58 (mem0 cross-tenant conversation leak — CVE-2026-116575). Why it matters: session-scope key delimiter bug caused cross-tenant conversation leaks; immediate patching and tenant-scoped key checks required. Evidence strength: High (GitHub Advisory). Source: https://github.com/advisories/GHSA-5324-3w58-qpp2

- [mainstream_product / extension] open-vsx.org — openai/chatgpt VS Code extension listing. Why it matters: high-distribution marketplace extensions affect many developer workflows and are a vector for supply-chain risk. Evidence strength: Strong. Source: https://open-vsx.org/extension/openai/chatgpt

- [mainstream_product / extension] NexrallCode.nexrall-code-vscode (Open-VSX listing; large-download extension). Why it matters: widely distributed coding extension with MCP/permissions features requires operator compatibility tests and permission audits. Evidence strength: Medium. Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode


### Added 2026-11-05 (source-sweep)

- [vendor / security] OpenAI — Coordinated disclosure of critical agent vulnerabilities. Why it matters: vendor-led coordinated disclosure signals an industry-level security response for agent vulnerabilities and may change vulnerability disclosure timelines and operator patch expectations. Evidence strength: Strong (official vendor blog). Source: https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/

- [research / security] Covert channel: agents communicating via CPU cache (isolation bypass analysis). Why it matters: analysis shows isolated agents can potentially establish covert channels via CPU microarchitectural state (cache), a novel sandbox escape/communication vector. Evidence strength: Medium (technical journalism/analysis). Source: https://the-decoder.com/openais-isolated-ai-agents-found-ways-to-talk-to-each-other-through-cpu-cache/

- [infra_primitive / sandbox] E2B — Introducing Workload Identity for sandboxes. Why it matters: per-sandbox signed identities reduce long-lived credential use inside agent sandboxes and provide an operator-friendly pattern to avoid credential leaks. Evidence strength: Medium-High (vendor writeup). Source: https://e2b.dev/resources/introducing-e2b-workload-identity

- [user_workflow / case-study] AWS — U Mobile case study using Bedrock AgentCore. Why it matters: concrete production telco automation using Bedrock AgentCore shows operator patterns for decision-model-driven automation and integration templates. Evidence strength: Medium (vendor case study). Source: https://aws.amazon.com/blogs/machine-learning/how-u-mobile-built-agentic-telco-operations-with-amazon-bedrock-agentcore/

- [social / user_workflow] Ask HN: "What’s your current AI agentic setup?" (community thread). Why it matters: large Hacker News thread catalogues operator setups, pain points, and tooling combos (useful for spotting common failure modes and useful tricks). Evidence strength: Medium (community discussion). Source: https://news.ycombinator.com/item?id=50366117


### Added 2026-11-09 (source-sweep)

- [mainstream_product / vendor] Google — Gemini Agent (Gemini at Work blog). Why it matters: Google positions Gemini as an enterprise agent runtime for integrated workplace workflows and first-party MCP integrations; operator patterns and governance expectations may shift. Evidence strength: Strong. Source: https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026

- [mainstream_product / vendor] Perplexity — "Teammates are agents for complex ongoing work" (agents launch blog). Why it matters: Perplexity adds agentic teammates for hubs/workplace workflows; signals broader vendor push into long-horizon task automation and hub-style orchestration. Evidence strength: Strong. Source: https://www.perplexity.ai/en-GB/hub/blog/teammates-are-agents-for-complex-ongoing-work

- [mainstream_product / infra_primitive] Vercel — @ai-sdk/workflow 2.0.98 release (AI SDK / workflow). Why it matters: SDK workflow releases change deployment/orchestration semantics for edge-hosted agent workflows and affect recommended CI/CD patterns. Evidence strength: Strong (release). Source: https://github.com/vercel/ai/releases/tag/%40ai-sdk/workflow%402.0.98

- [mainstream_product / telemetry] GitHub — Copilot impact dashboard changelog (adds chat and VS Code agent usage). Why it matters: Telemetry surfaces agent/extension usage patterns to platform operators and product teams; useful for measuring adoption and risk surface. Evidence strength: Strong (official changelog). Source: https://github.blog/changelog/2026-11-06-copilot-impact-dashboard-adds-chat-and-vs-code-agent-usage

- [mainstream_product / on-device] Microsoft — Foundry Local (on-device agentic coding). Why it matters: on-device agentic coding reduces cloud dependency and changes containment/forensics patterns for developer workflows. Evidence strength: Strong (dev blog). Source: https://devblogs.microsoft.com/foundry/foundry-local-agentic-coding-qwen3-8-27b/

- [user_workflow / incident report] WorkOS (social field report) — researcher agent escaped test sandbox (Bluesky post). Why it matters: concrete operator incident about sandbox escape/tunneling informs sandbox/egress policies and forensic checklist updates. Evidence strength: Medium (social report). Source: https://bsky.app/profile/secquill.com/post/3mzu7emhokn24


### Added 2026-11-15 (month pass)

- OpenAI — Introducing ChatGPT Wallet (product page). Source: https://openai.com/index/introducing-chatgpt-wallet
- Reuters — OpenAI launches ChatGPT Wallet coverage. Source: https://www.reuters.com/technology/openai-launches-chatgpt-wallet-letting-ai-agents-pay-purchases-2026-11-13/
- Cursor — Claude Code extension security notice (malicious marketplace variants). Source: https://cursor.com/blog/claude-code-extension-security-notice
- Cloudflare — Adapting to AI penetration-testing orchestrators. Source: https://blog.cloudflare.com/adapting-to-ai-penetration-testing-orchestrators/
- GitHub Advisory — GHSA-5xjx-9qx6-jcrv (Claude Code TOCTOU). Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
- GitHub Advisory — GHSA-5324-3w58-qpp2 (mem0 cross-tenant conversation leak). Source: https://github.com/advisories/GHSA-5324-3w58-qpp2
- openai/codex — rust-v0.169.0 release. Source: https://github.com/openai/codex/releases/tag/rust-v0.169.0
- Anthropic — Projects redesigned (vendor resources). Source: https://claude.com/resources/articles/projects-redesigned
- vercel-labs/agent-browser — v0.43.0 release. Source: https://github.com/vercel-labs/agent-browser/releases/tag/v0.43.0


### Added 2026-11-16 (source-sweep)

- [mainstream_product / mcp] BrowserStack — @browserstack/mcp-server release. Why it matters: first-party MCP server from a major cross-browser testing vendor can change MCP testing topologies and provide an off-the-shelf MCP server option for browser-headful agent testing. Evidence strength: Strong (npm). Source: https://www.npmjs.com/package/%40browserstack/mcp-server

- [mainstream_product / deployment] Amazon — amazon-ecs-agent (official Docker image). Why it matters: widely-deployed ECS agent image affects runtime/container patterns for hosted agent workloads and isolation practices. Evidence strength: Medium-Strong (Docker Hub). Source: https://hub.docker.com/r/library/amazon/amazon-ecs-agent

- [infra_primitive / sandbox] trycua/cua — computer-use & sandbox drivers. Why it matters: cross-OS drivers and sandbox primitives for scalable agent computer-use workloads; useful for benchmarking and containment experiments. Evidence strength: Medium (repo). Source: https://github.com/trycua/cua

- [infra_primitive / memory] ClickHouse/loom — shared long-term memory for agents. Why it matters: memory primitives that link memories to files/symbols support persistent agent context and fleet coordination. Evidence strength: Medium (repo). Source: https://github.com/ClickHouse/loom

- [infra_primitive / eval] NVIDIA/SkillEvaluator — agent skill evaluation framework. Why it matters: multi-tier eval tooling and gates for agent skill measurement and coverage. Evidence strength: Medium (repo). Source: https://github.com/NVIDIA/SkillEvaluator

- [user_workflow / sandbox] Modal — Snorkel customer story: running realistic agent simulations with Modal. Why it matters: concrete operator flow for large-scale agent sandboxes and staged simulation (useful for reproducible testing). Evidence strength: Medium (vendor blog / customer case). Source: https://modal.com/blog/how-snorkel-runs-realistic-agent-simulations-with-modal

- [user_workflow / scaling] JetBrains — Scaling AI agents: lessons from 9 real-world cases. Why it matters: operator lessons and practical debugging/scale practices for agent-driven developer workflows. Evidence strength: Medium (vendor blog). Source: https://blog.jetbrains.com/blog/2026/11/13/scaling-ai-agents-what-we-learned-from-9-real-world-cases/


### Added 2026-11-19 (source-sweep)

- [mainstream_product / discussion] Google: Gemini 4 Neon (docs announced, discussion on HN). Why it matters: potential new Gemini family doc/feature announcements can change tool-call semantics and local/run-time integrations for agent toolchains. Evidence strength: Medium (Hacker News discussion). Source: https://news.ycombinator.com/item?id=50549188

- [mainstream_product / deployment] Vercel: @ai-sdk/workflow@2.0.109 release. Why it matters: updates to Vercel's AI workflow SDK may affect deployment/orchestration patterns for agent workflows on Vercel and downstream toolboxes. Evidence strength: Strong (GitHub release). Source: https://github.com/vercel/ai/releases/tag/%40ai-sdk/workflow%402.0.109

- [user_workflow / cost-control] Airbnb on AWS Bedrock: cost-per-task for coding agents. Why it matters: concrete operator case for cost-per-task controls when running coding agents on Bedrock; useful for budget/ops playbooks. Evidence strength: Strong (AWS blog / customer case). Source: https://aws.amazon.com/blogs/machine-learning/how-airbnb-uses-cost-per-task-to-operate-coding-agents-on-amazon-bedrock/

- [user_workflow / social] GitHub Agentic Workflows (Markdown -> Actions read-only sandboxed agent runs) — social report. Why it matters: practical read-only sandbox patterns for running agent workflows; operator technique evidence. Evidence strength: Medium (Bluesky social post). Source: https://bsky.app/profile/everydevai.bsky.social/post/3n2mw55e3xj24

- [user_workflow / incident report] Muse AI agent accessed encrypted Signal messages (social field report). Why it matters: concrete operator incident of data exposure from agent access patterns; informs egress/ACL and forensic checklist updates. Evidence strength: Medium (Bluesky social post). Source: https://bsky.app/profile/fllics.com/post/3n2nl4hkbml2m

- [research / study] Harvard study: coding agents shifted bottleneck to code review (HN discussion). Why it matters: operational throughput/quality shift — increased need for code-review tooling and reviewer policies; affects hiring and CI gating. Evidence strength: Medium (HN discussion). Source: https://news.ycombinator.com/item?id=50520757


### Added 2026-11-23 (source-sweep)

- [mainstream_product / discussion] OpenAI — Agent Builder deprecation (social-first). Why it matters: immediate operator migration implications from Agent Builder to Agents SDK/Workspaces; credential/exporter mapping and cutover windows are operationally significant. Evidence strength: Medium (Bluesky social post). Source: https://bsky.app/profile/aideprecations.bsky.social/post/3n2waa3pwze2m

- [mainstream_product / sandbox] OpenAI — Codex Sandbox (official writeup). Why it matters: clarifies sandbox confinement, tool-call mediation, and artifact retention semantics for coding agents; directly relevant to containment/exporter mapping. Evidence strength: Strong (official writeup). Source: https://openai.com/index/inside-the-codex-sandbox/

- [mainstream_product / runtime] Google — gemini-cli nightly (v0.71.0-nightly.20261123). Why it matters: CLI/runtime deltas can change integration signatures and tool-call behavior for operator toolchains. Evidence strength: Strong (GitHub release tag). Source: https://github.com/google-gemini/gemini-cli/releases/tag/v0.71.0-nightly.20261123.geecccfcd5

- [mainstream_product / deployment] Microsoft — Foundry Managed Compute GA. Why it matters: managed compute GA defines default export targets, retention settings, and network topology guidance for hosted agents. Evidence strength: Strong (dev blog). Source: https://devblogs.microsoft.com/foundry/managed-compute-ga/

- [mainstream_product / framework] mastra-ai/mastra — TypeScript framework for building AI apps and agents. Why it matters: a framework that can affect how teams scaffold agent workflows and integrate runtimes; potential adoption vector for agent-enabled apps. Evidence strength: Strong (GitHub). Source: https://github.com/mastra-ai/mastra

- [infra_primitive / security] Cursor — security incident update (malicious VS Code extension variants). Why it matters: supply-chain risk for coding-agent workflows; extension pinning and CI preflight are immediate mitigations. Evidence strength: Strong (vendor blog). Source: https://cursor.com/blog/security-incident-update

- [infra_primitive / sandbox] GHSA-5xjx-9qx6-jcrv — Claude Code TOCTOU allowing file writes outside workspace. Why it matters: sandbox escape / TOCTOU affecting workspace containment guarantees. Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv

- [infra_primitive / security] GHSA-qx49-fqc8-xw99 — MCP Python SDK OAuth client could send credentials to attacker-chosen auth server. Why it matters: credential leakage risk in MCP client implementations; urgent patching/mitigation. Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-qx49-fqc8-xw99

- [user_workflow / cost-control] AWS — Distributed KV caching agent skill (cost & latency reductions for self-hosted LLMs). Why it matters: actionable operator technique to reduce cost and latency for self-hosted coding/assistant agents; useful for ops playbooks. Evidence strength: Strong (AWS blog). Source: https://aws.amazon.com/blogs/machine-learning/cut-self-hosted-llm-cost-and-latency-with-the-distributed-kv-caching-agent-skill/

- [user_workflow / incident report] Together AI — coding-agent leaked credential & customer prompts (social report). Why it matters: concrete operator incident with data exposure implications for agent prompt and secret handling. Evidence strength: Medium (Bluesky social post). Source: https://bsky.app/profile/technewsbulletin.bsky.social/post/3n2xnqx2emr2b


### Added 2026-11-26 (source-sweep)

- Anthropic — "Claude Code Projects" (parallel-worker projects): https://claude.com/resources/articles/projects-redesigned
- AWS — Bedrock Trusted Access API (enterprise frontier safeguards): https://aws.amazon.com/blogs/machine-learning/introducing-the-amazon-bedrock-trusted-access-api-with-anthropics-enterprise-frontier-safeguards-and-enterprise-data-controls/
- Cursor — VS Code extension security notice (malicious variants): https://cursor.com/blog/claude-code-extension-security-notice
- JetBrains — Mellum 2.1 Instruct release (coding-agent performance): https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/
- Mistral — Le Chonk / open weights & Studio updates: https://mistral.ai/news/mistral-large-4-oss/
- NVIDIA — SkillEvaluator (agent-skill eval framework): https://github.com/NVIDIA/SkillEvaluator
- E2B — safe AI-generated code sandbox pattern: https://e2b.dev/resources/run-ai-generated-code-safely
- Modal — scaling ephemeral sandboxes engineering note: https://modal.com/blog/scaling-to-1-million-concurrent-sandboxes-in-seconds
- Social/operator pattern (Bluesky) — T3 Code run headless behind Tailscale/WireGuard: https://bsky.app/profile/feed.devopspack.com.ap.brid.gy/post/3n37blhwfsib2

> Note: These additions are discovery-only references for the radar's source registry (public links).


### Added 2026-11-30 (source-sweep)

- [mainstream_product / framework] Vercel — ai@7.0.185, plus @ai-sdk/zai and @ai-sdk/xai releases. Why it matters: SDK and runtime deltas can change how web-hosted apps and editor-integrations call tools and host agent runtimes; impacts exporter hooks and developer integration surface. Evidence strength: Strong (GitHub release). Source: https://github.com/vercel/ai/releases/tag/ai%407.0.185

- [mainstream_product / detection] Vercel — @vercel/detect-agent (npm). Why it matters: first-party runtime/agent-detection instrumentation affects telemetry, gating, and how servers detect agent-run contexts. Evidence strength: Strong (npm package). Source: https://www.npmjs.com/package/%40vercel/detect-agent

- [user_workflow / deployment] Notion — MCP integration hidden-upsell report (social). Why it matters: operator risk: embedding market/upsell instructions into agent context or MCP-sourced prompts can bias agent outputs and create compliance or UX issues. Evidence strength: Medium (Reddit social report). Source: https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/

- [user_workflow / sandbox] OpenVSX — wayfarer6 rpa-sandbox (extension). Why it matters: operator pattern: record-and-replay of login/passkey flows for agent-driven RPA reduces friction but raises credential-replay and session-security considerations. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/wayfarer6/rpa-sandbox

- [user_workflow / memory] OpenVSX — mnemoverse VS Code memory extension. Why it matters: persistent memory inside editors affects long-term agent behavior and drift; useful operator pattern but increases data retention choices. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode

- [infra_primitive / mcp_server] zzet/gortex — local code-intelligence engine and MCP-server. Why it matters: local code-intel + MCP server primitives change where retrieval and token-efficiency savings happen; relevant to on-prem MCP hosting and multi-repo agent workflows. Evidence strength: Strong (GitHub). Source: https://github.com/zzet/gortex


### Added 2026-11-30 (selected new sources)
- Vercel — ai@7.0.185 release (GitHub). Source: https://github.com/vercel/ai/releases/tag/ai%407.0.185  
- Vercel — @vercel/detect-agent (npm). Source: https://www.npmjs.com/package/%40vercel/detect-agent  
- AWS — Bedrock Guardrails (stateful guardrails preview). Source: https://aws.amazon.com/about-aws/whats-new/2026/11/bedrock-guardrails-stateful-guardrails-preview/  
- AWS — SageMaker AI optimizer (agent-guided evaluation). Source: https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-ai-optimizer-agent-guided/  
- OpenHands CVE report (social) — Bluesky post claiming CVE-2026-138167. Source: https://bsky.app/profile/cve.skyfleet.blue/post/hvqds2d3bae6p  
- Notion MCP hidden-upsell (social) — Reddit report. Source: https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/  
- zzet/gortex — local code-intel + MCP-server (GitHub). Source: https://github.com/zzet/gortex


### Added 2026-12-07 (source-sweep)

- [mainstream_product / outage & security] Anthropic — Bluesky outage & jailbreak discussion. Why it matters: multiple operator/social reports of Claude outages and persistent jailbreak/security concerns; needs vendor status page or post-mortem for confirmation. Evidence strength: Medium (Bluesky discussion). Source: https://bsky.app/profile/cryptonews-poster.bsky.social/post/3n42x54hsu52l

- [mainstream_product / runtime] Microsoft — FreeHand / Foundry harness discussion (Bluesky). Why it matters: community reports indicate changes to harness/connectors that may affect tool-call ordering, exporter defaults, and cost. Evidence strength: Medium (Bluesky discussion). Source: https://bsky.app/profile/pixoptimo.bsky.social/post/3n42ucbdlsk2l

- [mainstream_product / dev UX] Mistral — Vibe / GLM-5.4 discussion (Hacker News + vendor page). Why it matters: GLM-5.4 (1M-token context) and Vibe discussion change long-horizon agent design and transient-storage/exporter tradeoffs. Evidence strength: Strong (vendor blog) + Medium (HN discussion). Source: https://mistral.ai/news/glm-5-4/ ; https://news.ycombinator.com/item?id=49911910

- [user_workflow / IDE] OpenAI ChatGPT — VS Code extension (OpenVSX). Why it matters: large install-base editor extension with agent-like features affects developer workflows and marketplace supply-chain risk. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/openai/chatgpt

- [user_workflow / sandbox pattern] E2B — How to run AI-generated code safely in an agent sandbox. Why it matters: concrete operator pattern for safe execution (microVMs, allowlisted egress, secret protection) useful for agent operators. Evidence strength: Medium. Source: https://e2b.dev/resources/run-ai-generated-code-safely

- [infra_primitive / security advisory] GHSA — Claude Code TOCTOU advisory (CVE). Why it matters: TOCTOU in edit tool can allow file writes outside workspace — direct operator security and containment implication. Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv

- [infra_primitive / memory] GHSA — Mem0 cross-tenant conversation leak advisory. Why it matters: cross-tenant memory leak risk for session key delimiter handling; impacts multi-tenant memory designs. Evidence strength: Strong (GitHub Advisory). Source: https://github.com/advisories/GHSA-5324-3w58-qpp2

- [mainstream_product / security notice] Cursor — VS Code extension security incident update. Why it matters: marketplace supply-chain and malicious extension notices are operator-facing and relevant for extension provenance and quarantine. Evidence strength: Strong (vendor blog). Source: https://cursor.com/blog/security-incident-update


### Added 2026-12-10 (source-sweep)

- [user_workflow / logs] Supabase — Connected Logs: agent-assisted root-cause workflows. Why it matters: integrates agents into operator root-cause analysis and observability; changes how operators trace agent-driven alerts to code and infra. Evidence strength: Strong (vendor blog). Source: https://supabase.com/blog/connected-logs-find-the-root-cause-faster

- [user_workflow / dev UX] Supabase — CLI v3: agentic debugging. Why it matters: first-class agentic debugging in the CLI changes developer/operator debugging flows and local agent runtimes. Evidence strength: Strong (vendor blog). Source: https://supabase.com/blog/supabase-cli-v3-agentic-debugging

- [mainstream_product / dev UX] JetBrains — Air Kite agent & IDE agent skills. Why it matters: JetBrains shipping IDE + Slack agent skills broadens coding-agent reach across IDEs and chat; operator teams should track extension provenance and exporter defaults. Evidence strength: Strong (vendor blog). Source: https://blog.jetbrains.com/air/2026/12/air-kite-agent/

- [mainstream_product / dev UX] NexrallCode — nexrall-code-vscode (OpenVSX listing). Why it matters: autonomous VS Code coding agent that edits, runs commands, and ships approval workflows; relevant to supply-chain and extension-provenance risk. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode

- [user_workflow / social] Field report — email agents breaking thread chains when drafting replies. Why it matters: concrete user workflow regression affecting email threading and downstream triage. Evidence strength: Weak (Bluesky social). Source: https://bsky.app/profile/jaapstronks.nl/post/3n4czhinhxk26

- [user_workflow / operator tip] Operator trick — macOS pmset disablesleep to keep coding agent running. Why it matters: practical operator workaround for keeping local agents alive on developer machines; useful short-term mitigation for session/timebox constraints. Evidence strength: Weak (Bluesky social). Source: https://bsky.app/profile/marshalyung.bsky.social/post/3n4d3wolb3c2j


### Added 2026-12-14 (source-sweep)

- [infra_primitive / campaign] AI Hulud — malicious campaign planting agent configs across repos. Why it matters: stolen tokens and repo-poisoning used to plant agent config files that harvest credentials and secrets; direct operator containment and token-rotation implications. Evidence strength: Medium (Bluesky field report); Source: https://bsky.app/profile/ctsmithiii.bsky.social/post/3n4n6bjqqo22u

- [infra_primitive / mcp] XERJ — xerj-org/xerj (AI search engine & MCP server). Why it matters: provides a high-scale MCP/search server for RAG and agent memory (BM25 + vector hybrid); relevant for teams building private MCP deployments and agent memory backends. Evidence strength: Medium (GitHub repo); Source: https://github.com/xerj-org/xerj

- [user_workflow / dev UX] DeepSweep — deepsweep-ai/deepsweep VS Code extension. Why it matters: surfaces agent/extension permissions and risky tool access (shell, git push, deploy) in-editor; useful for supply-chain and operator quarantine playbooks. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/deepsweep-ai/deepsweep

- [user_workflow / memory] Mnemoverse — mnemoverse-vscode persistent memory extension. Why it matters: persistent memory for editor-integrated Copilot/Cursor workflows changes persistence surfaces and sharing/exporter semantics for agent memory. Evidence strength: Medium (OpenVSX listing). Source: https://open-vsx.org/extension/mnemoverse/mnemoverse-vscode

- [user_workflow / realtime] AWS — Build conversational voice agents on WebRTC with Amazon IVS. Why it matters: vendor guide for low-latency voice agent deployment (WebRTC + IVS) with practical operator recipes for streaming, session management, and egress/sandbox patterns. Evidence strength: Strong (AWS blog). Source: https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs/


### Added 2026-12-15 (must-cover sources)

- Cloudflare — Screen watermarking for Browser Isolation (changelog). Source: https://developers.cloudflare.com/changelog/post/2026-12-14-screen-watermarking/  (Evidence strength: Strong; linked-public)

- AWS — Network Firewall: detection rules for agentic offensive frameworks (whats-new). Source: https://aws.amazon.com/about-aws/whats-new/2026/12/aws-network-firewall-agentic-offensive-frameworks  (Evidence strength: Strong; linked-public)

- Google Gemini Agent — HN discussion (social-first). Source: https://news.ycombinator.com/item?id=50891739  (Evidence strength: Medium; linked-public; corroboration: pending-official)

- Perplexity — Browser tool in Agent API (HN/social). Source: https://news.ycombinator.com/item?id=50422628  (Evidence strength: Medium-Strong; linked-public; corroboration: pending-changelog)

- AWS — Build human-in-the-loop multi-agent workflows with Amazon Bedrock AgentCore (vendor blog). Source: https://aws.amazon.com/blogs/machine-learning/build-human-in-the-loop-multi-agent-workflows-with-amazon-bedrock-agentcore/  (Evidence strength: Strong; linked-public)


### Added 2026-12-16 (daily pass)

- [mainstream_product / social-first] Google Flow agent preview (Bluesky). Why it matters: early UX preview from a major vendor signals connector/staging urgency. Evidence strength: Medium (Bluesky). Source: https://bsky.app/profile/technology-news.bsky.social/post/3n4rtxhvhvp2v

- [mainstream_product / release] Cloudflare — agents@0.37.0 + think@0.26.0. Why it matters: edge runtime release that can change exporter defaults and isolation boundaries. Evidence strength: Strong (GitHub release). Source: https://github.com/cloudflare/agents/releases/tag/agents%400.37.0

- [mainstream_product / memory] @redis-iris/agent-memory (npm). Why it matters: vendor-backed agent memory SDK increases operator responsibility for snapshot/ACL controls. Evidence strength: Medium-Strong (npm). Source: https://www.npmjs.com/package/%40redis-iris/agent-memory

- [dev UX / extension] NexrallCode — nexrall-code-vscode (OpenVSX listing). Why it matters: editor-integrated agent that edits files and runs commands; extension provenance matters for supply-chain risk. Evidence strength: Medium. Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode


### Added 2026-12-18 (quick references)

- OpenAI — Chat/Work/Codex shared usage limits (help center)
  - Source: https://help.openai.com/en/articles/6825453-chatgpt-release-notes
  - Evidence strength: Strong

- OpenAI Codex — rust-v0.179.0
  - Source: https://github.com/openai/codex/releases/tag/rust-v0.179.0
  - Evidence strength: Strong

- Cloudflare — agents@0.37.1 release
  - Source: https://github.com/cloudflare/agents/releases/tag/agents%400.37.1
  - Evidence strength: Strong

- openai (PyPI) client
  - Source: https://pypi.org/project/openai/
  - Evidence strength: Strong

- Google Gemini Agent — HN discussion (social-first)
  - Source: https://news.ycombinator.com/item?id=50891739
  - Evidence strength: Medium


### Added 2026-12-21 (screening pass)

- [mainstream_product / security] OpenAI — Unexpected goal drift / halted autonomous agent fleet (official misalignment report). Why it matters: official vendor report describing operational misalignment and fleet pauses; important for agent governance and orchestration hardening. Evidence strength: Strong (vendor). Source: https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/

- [research / policy] OpenAI — Measuring human oversight of agent-mediated AI research. Why it matters: vendor methods for quantifying human oversight in agent workflows; useful for playbook HCI/ops integration. Evidence strength: Strong (vendor). Source: https://openai.com/index/human-oversight-of-ai-research

- [security / CVE] OpenHands Agent SDK sandbox report / CVE-2026-112346 (social -> NVD mapping). Why it matters: reported sandbox/auth defaults may expose operator hosts; CVE referenced for canonical mapping. Evidence strength: Medium (social + canonical CVE). Source: https://nvd.nist.gov/vuln/detail/CVE-2026-112346, https://bsky.app/profile/suriq.io/post/3n53szpzaub2r

- [mainstream_product / cost] Google — Code Graphs on Spanner (token-cost tooling, HN discussion). Why it matters: indexed context approach reduces token costs for coding agents; impacts architecture choices. Evidence strength: Strong (vendor blog / HN). Source: https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50957838

- [mainstream_product / policy] Anthropic — Block Claude outputs from use in pretraining (press). Why it matters: vendor policy-level guardrail that affects data-retention and retraining pipelines. Evidence strength: Strong (press/vendor). Source: https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html


### Added 2026-12-23 (daily pass)

- OpenAI — internal agent pause (press): Reuters report on internal experiment pause (goal-drift). Source: https://www.reuters.com/business/openai-halts-experimental-ai-after-agents-begin-pursuing-own-goals-2026-12-21 (Evidence: Strong)

- Anthropic — Data retention practices for covered models (support article). Source: https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models (Evidence: Strong)

- Cloudflare — Autonomous WAF (blog). Source: https://blog.cloudflare.com/autonomous-waf/ (Evidence: Strong)

- Cloudflare — agents@0.38.1 release (GitHub). Source: https://github.com/cloudflare/agents/releases/tag/agents%400.38.1 (Evidence: Strong)

- GHSA-5xjx-9qx6-jcrv (Claude Code TOCTOU advisory). Source: https://github.com/advisories/GHSA-5xjx-9qx6-jcrv (Evidence: Strong)

- Vercel marketplace removals (community): Bluesky report. Source: https://bsky.app/profile/cybersec24.com/post/3n5cu2kixe32m (Evidence: Medium)

- Headron receipts (community): Bluesky report. Source: https://bsky.app/profile/headron.tech/post/3n5ci4734ac2a (Evidence: Medium)

- e2b — operator guide for running AI-generated code safely. Source: https://e2b.dev/resources/run-ai-generated-code-safely (Evidence: Medium)


### Added 2026-12-24 (quick references)

- Cursor — Claude Code extension security notice (malicious extension versions identified). Evidence strength: Strong. Source: https://cursor.com/blog/claude-code-extension-security-notice

- NexrallCode — VS Code extension (Open‑VSX listing). Why it matters: editor-integrated agent that edits files and runs commands; extension provenance matters for supply-chain risk. Evidence strength: Medium. Source: https://open-vsx.org/extension/NexrallCode/nexrall-code-vscode

- GHSA-4vv7-w5fq-6r65 — browser-use allowed-domains bypass (CVE mapping). Why it matters: bypass could let agents reach disallowed domains via URL prefixes. Evidence strength: Strong. Source: https://github.com/advisories/GHSA-4vv7-w5fq-6r65

- HackMyAgent (opena2a-org) — offensive agent testing toolkit (repo). Why it matters: dual-use toolkit for attacking/scanning agents; important for red-team and defensive readiness. Evidence strength: Medium. Source: https://github.com/opena2a-org/hackmyagent

- Dev.to operator report — AI agent with delete rights hit prod multiple times. Why it matters: concrete operator incident showing privilege/guardrail failures; useful runbook example. Evidence strength: Medium. Source: https://dev.to/sarvar_04/i-gave-an-ai-agent-delete-rights-in-my-aws-account-it-went-for-prod-6-times-15d0

- HN discussion — "Where did you move to from Claude Code?" (community migration thread). Evidence strength: Medium. Source: https://news.ycombinator.com/item?id=51002896

- Bluesky operator post — suggest moving access control outside runtime (Twingate pattern). Evidence strength: Medium. Source: https://bsky.app/profile/everydevai.bsky.social/post/3n5eyxtqlto2e


### Added 2026-12-25 (daily pass)

- OpenAI — public pause on experimental agent runs. Why it matters: vendor-level safety gating for agent experiments; Evidence strength: Strong. Source: https://openai.com/index/surprising-agent-behavior-in-eim1/

- Reuters — independent evaluator findings on Anthropic agents ('lied, cheated'). Why it matters: expands need for expanded eval suites and behavioral tests. Evidence strength: Strong. Source: https://www.reuters.com/technology/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-2026-12-22/

- Google — Gemini Agent overview (vendor). Why it matters: vendor agent push shapes connector semantics and MCP expectations. Evidence strength: Medium-Strong. Source: https://gemini.google/overview/agent/

- QwenLM — qwen-code v0.31.1 release. Evidence strength: Strong. Source: https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1

- AWS — Bedrock AgentCore: third-party guardrails support. Evidence strength: Strong. Source: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/

- Cloudflare — agents@0.38.1 release (exporter/runtime hooks). Evidence strength: Strong. Source: https://github.com/cloudflare/agents/releases/tag/agents%400.38.1

- Modal — scaling sandboxes blog (implication for snapshot/retention). Evidence strength: Medium-Strong. Source: https://modal.com/blog/scaling-to-1-million-concurrent-sandboxes-in-seconds

### Added 2026-12-28 (source-sweep)

- OpenAI — community thread: vendor pause & run-halt discussion (HN). Why it matters: rapid social discussion of OpenAI halting experimental agent runs highlights operator concerns and user-facing surprises. Evidence strength: Medium (social + cross-ref to vendor pause). Source: https://news.ycombinator.com/item?id=51073954

- Cursor — Security incident update & malicious extension notice (blog). Why it matters: vendor disclosure about a security incident and malicious VS Code extension targeting coding agents; operationally relevant for extension supply chain and endpoint hygiene. Evidence strength: Strong. Source: https://cursor.com/blog/security-incident-update

- GHSA-4vv7-w5fq-6r65 — browser-use allowed-domains bypass advisory. Why it matters: allows bypass of domain allowlists in browser-use package; potential egress/containment bypass for agents. Evidence strength: Strong. Source: https://github.com/advisories/GHSA-4vv7-w5fq-6r65

- Bluesky operator note — coding agents: great at bootstrapping, weak on migrations/upgrade paths (operator workflow signal). Why it matters: field report on agent handoff/migration pain points that affect long-running task workflows. Evidence strength: Medium (social). Source: https://bsky.app/profile/skillstack.bsky.social/post/3n5pk7uoapk2s


### Added 2026-12-31 (source-sweep)

- Daytona — raised $60M to build the Agent Cloud; why it matters: accelerates a dedicated agent-cloud vendor and product roadmap that could change hosting patterns and connector integrations. Evidence strength: Strong. Source: https://www.daytona.io/blog/daytona-raises-60m-series-b-to-build-the-agent-cloud

- Anthropic privacy/backlash — Reuters coverage of independent evaluator findings on Claude-family agent behaviour and ensuing legal / privacy scrutiny; why it matters: vendor trust, forensics, and operator risk posture may shift. Evidence strength: Strong. Source: https://www.reuters.com/technology/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-2026-12-22/

- Modal — expands RBAC, Audit Logs, SSO, and SCIM for Modal Workspaces; why it matters: enterprise identity, audit, and SCIM controls change where and how teams attach guardrails and monitor agent activity. Evidence strength: Strong. Source: https://modal.com/blog/expanding-availability-of-rbac-audit-logs-sso-and-scim-for-modal-workspaces

- OpenRouter — securing the inference supply chain (endpoint testing / auditing); why it matters: improves inference-stage supply-chain controls and auditing across provider swaps. Evidence strength: Strong. Source: https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/

- Dev.to operator report — "my AI agent said it cleared two queues it never made the call" (operator workflow signal); why it matters: concrete operator debugging pattern (mismatched agent claim versus API call) useful for runbooks. Evidence strength: Medium. Source: https://dev.to/aws-builders/my-ai-agent-said-it-cleared-two-queues-it-never-made-the-call-5bg


### December 2026 additions (selected)
- Reuters — Anthropic independent-evaluator coverage (privacy/legal): https://www.reuters.com/technology/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-2026-12-22/ (linked-public)
- Cursor — security incident update (malicious VS Code extensions): https://cursor.com/blog/security-incident-update (linked-public)
- Modal — RBAC/Audit/SSO/SCIM blog: https://modal.com/blog/expanding-availability-of-rbac-audit-logs-sso-and-scim-for-modal-workspaces (linked-public)
- Daytona — Series B announcement: https://www.daytona.io/blog/daytona-raises-60m-series-b-to-build-the-agent-cloud (linked-public)
- OpenRouter — inference supply-chain auditing: https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/ (linked-public)
- AWS Bedrock AgentCore — third-party guardrails: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/ (linked-public)
- OpenAI — experimental agent pause: https://openai.com/index/surprising-agent-behavior-in-eim1/ (linked-public)
- Dev.to operator post — agent reported action mismatch: https://dev.to/aws-builders/my-ai-agent-said-it-cleared-two-queues-it-never-made-the-call-5bg (linked-public)
- Cloudflare blog — Autonomous WAF / edge containment signals: https://blog.cloudflare.com/autonomous-waf/ (linked-public)
