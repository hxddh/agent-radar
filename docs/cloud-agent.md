# True Cloud Agent Operation

The `automation/` task cards are instructions. True 24/7 operation is provided by GitHub Actions in `.github/workflows/cloud-agent.yml`.

## How It Works

1. GitHub Actions wakes up on a schedule.
2. The hosted runner checks out the repository.
3. `scripts/cloud_agent_runner.py` calls GitHub Models with the GitHub Actions `GITHUB_TOKEN` by default. It can optionally call the OpenAI-compatible Vercel AI Gateway endpoint directly, or the OpenAI Responses API when an API key is configured.
4. The runner collects source lanes, scores source items, applies source-cache novelty penalties, and trims the source snapshot.
5. The cloud agent returns source-backed full-file updates for allowed Markdown files.
6. The runner writes audit metadata to `automation/runs/YYYY-MM.md`, source health to `automation/source-health.md`, source lane health to `automation/source-lanes.md`, source memory to `automation/source-cache.jsonl`, and structured telemetry to `automation/telemetry/YYYY-MM.jsonl`.
7. The workflow runs validation, tests, Python compilation, and obvious secret scanning.
8. If files changed and checks pass, the workflow commits and pushes to `main`.

This does not depend on a local desktop, local Codex app automation, or a local machine staying online.

## Default: No OpenAI API Key Required

The default provider is GitHub Models:

```text
AGENT_RADAR_MODEL_PROVIDER=github-models
GITHUB_MODEL=openai/gpt-4o
```

GitHub-hosted runners provide `GITHUB_TOKEN` automatically, and GitHub Models supports `models: read` workflow permission. No OpenAI API key is required for this default mode.

## Recommended: Low-Cost Vercel AI Gateway Mode

For the full cloud-agent setup without paid search services, set a repository secret:

```text
AI_GATEWAY_API_KEY
```

and repository variables:

```text
AGENT_RADAR_MODEL_PROVIDER=vercel-ai-gateway
CHEAP_SCREEN_MODEL=openai/gpt-5-mini
MAIN_RESEARCH_MODEL=openai/gpt-5-mini
FINAL_SYNTHESIS_MODEL=openai/gpt-5-mini
MAX_PUBLIC_SOURCE_ITEMS=
PUBLIC_SOURCE_COLLECTION=true
COLLECT_REDDIT=false
COLLECT_REDDIT_RSS=true
COLLECT_BLUESKY=true
COLLECT_DEVTO=true
COLLECT_LOBSTERS=true
SOCIAL_FEEDS=
REDDIT_SUBREDDITS=LocalLLaMA,MachineLearning,ClaudeAI,GithubCopilot,Cursor,ChatGPTCoding,mcp,agentdevelopment
MAX_AI_GATEWAY_CALLS_PER_TASK=
MAX_PROMPT_CHARS=120000
DRY_RUN_ON_BUDGET_EXCEEDED=true
# Pinned in cloud-agent.yml since v0.26.0; repository variables no longer override these.
AI_GATEWAY_FALLBACK_MODELS=openai/gpt-5-nano
AI_GATEWAY_SCREEN_FALLBACK_MODELS=google/gemini-2.5-flash-lite
CHINESE_MIRROR_MODEL=openai/gpt-5-mini
# Paid Gateway credits only: put anthropic/claude-haiku-4.5 first in all three.
AI_GATEWAY_MAX_OUTPUT_TOKENS=32768
MAX_RELEASE_REPOS=20
MAX_RELEASES_PER_REPO=3
MAX_SOURCE_WORKERS=12
MAX_COLLECT_SECONDS=60
RELEASE_REPOS=openai/codex,modelcontextprotocol/servers,modelcontextprotocol/python-sdk,modelcontextprotocol/typescript-sdk,elizaOS/eliza
CHANGELOG_FEEDS=
CHANGELOG_PAGES=
```

This mode uses Vercel AI Gateway only for model inference. It does not call paid web-search services such as Grok search, Perplexity, Search1API, SocialCrawl, or Tavily. The runner collects only free public signals from:

- Hacker News Algolia API
- Reddit subreddit RSS (`COLLECT_REDDIT_RSS=true` by default; legacy search JSON behind `COLLECT_REDDIT=true`)
- Bluesky, Dev.to, Lobsters, optional X API, and configurable `SOCIAL_FEEDS` RSS bridges
- GitHub REST API with `GITHUB_TOKEN`
- GitHub releases and tags for configured and discovered repos
- Public RSS feeds for official blogs, changelogs, and arXiv categories
- Official public changelog/news pages when RSS is unavailable
- Package and marketplace sources: npm, PyPI RSS updates plus package metadata JSON, crates.io, Open VSX, and Docker Hub

Model routing stays bounded but discovery-oriented:

- `source-sweep`: GPT-5 Mini screens public signals, then GPT-5 Mini writes only `research-log.md` and `sources.md`.
- `promote-candidates`: GPT-5 Mini automatically promotes at most 3 high-quality candidates from `research-log.md`.
- `daily` (v0.27.0): after screening, one `FINAL_SYNTHESIS_MODEL` call per source read (at most 12 full pages and 5 short posts) extracts quoted facts, then one call writes the report. `EVIDENCE_DAILY=false` restores title synthesis, which is also the automatic fallback.
- `weekly` and `monthly`: GPT-5 Mini screens public signals, then GPT-5 Mini performs final synthesis (default `MAX_AI_GATEWAY_CALLS_PER_TASK=2`).

### Why the route is paid, and why only Mini

Telemetry located the quality bottleneck precisely. Collection is unchanged between the paid and free routes (~790 items/day across 17 lanes, ~87k prompt chars), and synthesis was healthy on the free GPT-OSS 120B (`model_mainstream_recall` 0.71 -> 1.00). What collapsed was the **candidate pool**: 95 on the paid route down to 16, and synthesis can only write about what screening surfaced.

`SCREENING_SHARD_GROUPS=4` keeps the four lanes separate: merging them into two saved free quota at the cost of roughly half the pool.

Three days of real token telemetry, priced against the $4/month budget: the whole route on GPT-5 Mini is about **$1.91/month (48%)**. GPT-5 overruns it anywhere it is placed (105-129%), so Mini everywhere is the best available route, with headroom for usage spikes. Note that screening is not as cheap as "it reads a lot and writes almost nothing" suggests — its candidate JSON is substantial, and roughly 80% of the screening bill is output tokens.

Synthesis moved off the free GPT-OSS 120B after it lost the 2026-08-02 weekly to `report lacks substantive 中文 content with CJK text` — a recurring free-tier failure that costs a whole report.

Per-model token usage is recorded in `automation/telemetry/YYYY-MM.jsonl` (`token_usage`, `input_tokens`, `output_tokens`) and in the run log, so actual spend is measurable rather than estimated.

Fallback is tiered by workload and is not part of the normal route, and every fallback target is a free model: a failed Mini call drops to Gemini 2.5 Flash Lite (screening) or Flash Lite then GPT-5 Nano (synthesis). A billing or quota problem therefore degrades quality instead of failing the run. Fallback is limited to a 408/429/5xx response, transport timeout, empty response, or malformed/truncated JSON. The 32,768-token ceiling is an output cap rather than prepaid usage; tokens are billed only when generated.

This keeps paid search calls at zero. Model usage is bounded by the fixed task route, `MAX_PUBLIC_SOURCE_ITEMS`, `MAX_AI_GATEWAY_CALLS_PER_TASK`, and `MAX_PROMPT_CHARS`.

## Expanding Official Source Coverage

The Python code ships only OpenAI and GitHub blogs as built-in RSS feeds plus the Cursor and Anthropic pages, but `.github/workflows/cloud-agent.yml` now enables a broader vendor set **by default** (no repository variable required). The workflow default adds:

- Feeds: Hugging Face Blog, AWS What's New, Vercel changelog. (All verified working in a live run. The Google Developers Blog feed URL returned 404 and was dropped; add it back via `CHANGELOG_FEEDS` once you confirm its current RSS path.)
- Pages: Devin release notes, Replit updates, Warp changelog, Cloudflare changelog, Factory news, Amp Chronicle, Raycast changelog. (All verified working in a live run.)

Items are `name=url`, comma-separated. RSS feeds are preferred (the parser handles RSS 2.0, RSS 1.0/RDF, and Atom, including attribute-bearing `<item rdf:about=...>` / `<entry>` tags); pages are anchor-scraped when no feed exists. A feed or page that 404s is recorded in `automation/source-health.md` but does not block the run, and the collector auto-recovers once it works again.

To change the set, override the `CHANGELOG_FEEDS` / `CHANGELOG_PAGES` repository variables (Settings → Secrets and variables → Actions → Variables); any value there replaces the workflow default. To pin an exact set from a `.env`-style config:

```env
CHANGELOG_FEEDS=huggingface-blog=https://huggingface.co/blog/feed.xml,aws-whats-new=https://aws.amazon.com/about-aws/whats-new/recent/feed/,vercel-changelog=https://vercel.com/atom
CHANGELOG_PAGES=devin-releases=https://docs.devin.ai/release-notes/overview,replit-updates=https://docs.replit.com/updates,warp-changelog=https://docs.warp.dev/changelog,cloudflare-changelog=https://developers.cloudflare.com/changelog/,factory-news=https://factory.ai/news,amp-chronicle=https://ampcode.com/chronicle,raycast-changelog=https://www.raycast.com/changelog
```

Notes on source reliability:

- `api.github.com` calls (search, release, tag lanes) are throttled by `GITHUB_API_MIN_INTERVAL` (default `0.5` seconds) so concurrent workers do not trip GitHub's secondary (burst) rate limit, which returns 403 even with a valid token. Lower it only if you see the github lanes finishing well under `MAX_COLLECT_SECONDS`; raise it if 403s persist.
- Reddit RSS is aggressively rate-limited by Reddit; `REDDIT_RSS_BATCH_SIZE=1` (default) polls one subreddit per run window. Persistent 429s mean Reddit is blocking the runner IP — reduce `REDDIT_SUBREDDITS`, or disable with `COLLECT_REDDIT_RSS=false` and rely on HN/Bluesky/Lobsters for community signal.
- X/Twitter requires a paid `X_BEARER_TOKEN`; it stays off unless the secret and `X_SEARCH_QUERIES` are set.
- Reddit OAuth (v0.25.0): add repository secrets `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET` from a Reddit "script" app (https://www.reddit.com/prefs/apps). With both set, the `reddit-api:<subreddit>` lane replaces RSS and uses app-only OAuth, which Reddit serves from GitHub Actions IPs that RSS gets 429 on. Without them nothing changes.
- Hacker News requires `HN_MIN_POINTS` points (default `10`, pinned in the workflow); `0` restores the unfiltered newest-first feed, which was mostly 0-point posts.
- Repos found in `agent-watchlist.md` / `sources.md` get a release collector only with at least `MIN_CONTEXT_REPO_STARS` stars (default `200`). `DEFAULT_RELEASE_REPOS` and the `RELEASE_REPOS` variable are never filtered. `research-log.md` is no longer read for repos. Tags are fetched only for repos with no GitHub releases.
- General feeds (`aws-whats-new`, `producthunt`, `jetbrains-blog`, `meta-ai-blog`, Hugging Face blog) keep only items matching agent topics. Page collectors drop navigation links and list entries under the page's own path first.
- Model routing (v0.26.0): each gateway call states its role (`screen`, `synthesis`, `mirror`), which picks the fallback chain and timeout. Before, the role was inferred from the model name, so with every stage pinned to `gpt-5-mini` all calls took the screening chain (Gemini Flash Lite) and the 300s screening timeout. A model the Gateway will not serve this account (403/404), or any client error other than 401 on a non-primary model, is skipped for the rest of the call. A 401 (invalid Gateway key, shared by every model) and any other client error on the primary (a malformed payload) stop the chain. The 中文 mirror calls `CHINESE_MIRROR_MODEL`, then `FINAL_SYNTHESIS_MODEL`. The Gateway account is on the free tier, which refuses Claude models with HTTP 403 (seen 2026-10-03), so every pinned model is one the free tier serves.
- `collect-status` lists collectors no run has touched in 7 days separately, as retired, renamed, or rotated out, instead of showing them as live outages.

Recommended source budgets (code defaults when `MAX_PUBLIC_SOURCE_ITEMS` is unset):

- `daily`: 50 public source items (screening pass compresses the shortlist)
- `source-sweep`: 120 public source items
- `weekly`: 120 public source items
- `monthly`: 160 public source items

Leave GitHub `vars.MAX_PUBLIC_SOURCE_ITEMS` unset unless you intentionally want one global cap for all tasks. Setting it to `80` overrides every task (including source-sweep) and increases daily prompt size without adding breadth.

Context efficiency (v0.5.2+):

- `CONTEXT_SLICING=true` (default): daily context injects only today's day block; weekly injects this ISO week's daily blocks; `research-log.md` keeps candidate inbox + recent tail; `agent-watchlist.md` uses a compact index for daily/weekly/monthly.
- Daily slim profile (v0.5.6+): daily context reads `sources.md`, `radar.md`, `agent-watchlist.md`, and `research-log.md` only; `playbook.md`, `storage-angle.md`, and `user-field-notes.md` remain writable but are not injected unless you expand the profile.
- Weekly/monthly slim profile (v0.5.8+): context skips `playbook.md`, `storage-angle.md`, and `user-field-notes.md` (weekly) or `playbook.md` and `storage-angle.md` (monthly); files remain writable.
- `build_prompt()` applies a global `MAX_PROMPT_CHARS` budget: source/screening block first, then repository context.
- `SHARED_SCREENING=true` (default): `auto` mode reuses one screening JSON across tasks in the same run.
- `auto` mode with Vercel AI Gateway also reuses one scored source pool across tasks (`prepare_shared_source_collection`) and one preflight Flash screening pass (`preflight_shared_screening`).
- v0.5.12+: full screening JSON is written to `automation/screening/YYYY-MM-DD.json`; main prompts inject a compact top-N summary. `MAX_RESPONSE_CHARS` and `MAX_DAILY_APPEND_CHARS` cap model output size. Stale source-sweeps skip when screening has no new candidates (`SKIP_SOURCE_SWEEP_WHEN_STALE=true`).
- `SOURCES_CONTEXT_CHARS=6000` caps `sources.md` in daily/source-sweep context (intro + recent example tail).
- `MAX_CONTEXT_FILE_CHARS=20000` caps auxiliary context files (output targets use `MAX_FILE_CHARS`).
- `prompts/runner-rules.md` holds shared JSON/bilingual/safety/evidence rules (injected once per task; task prompts stay focused).
- `docs/maintenance.md` and `automation/runbook.md` are human-facing; excluded from model context unless `INCLUDE_MAINTENANCE_CONTEXT=true` or `INCLUDE_RUNBOOK_CONTEXT=true`.
- `python scripts/agent_radar.py brief` shows recent `prompt_chars` / `context_chars` / `output_chars` from telemetry.

The runner samples across source lanes before trimming to the budget, so one noisy lane cannot consume the entire daily source window.

The runner also scores items before prompt construction. Scoring considers source lane, novelty, adoption evidence, infrastructure keywords, and prior appearances in `automation/source-cache.jsonl`.

Every run records:

- task name
- provider and models used
- Vercel AI Gateway call count
- public source item count
- changed file count
- budget status
- fallback usage
- source errors
- source lane stats
- duration

Daily, weekly, and monthly reports use block bilingual sections: weekly and monthly files have a full `## English` section followed by a full `## 中文` section; daily files use `### English` then `### 中文` under each day. Existing `daily/YYYY-MM.md` files are append-only; existing `weekly/YYYY-Www.md` and `monthly/YYYY-MM.md` files require `replace_section` (not `full`). Short metadata fields stay on one line as `中文值（English value）` or language-neutral English lines; URLs are written once. The runner rejects report updates where fewer than 60% of substantive English lines have a real Chinese counterpart.

See `docs/architecture.md` for the full architecture.

## Automated Social Sources (No Manual Link Entry)

Vercel AI Gateway mode collects social/community signals automatically. Two-stage routing sends the raw public snapshot only to the screening model; the synthesis model receives the screening JSON plus trimmed repository context. In `auto` mode, one collector snapshot is shared across all tasks in the run; since v0.25.0 a single screening task (a daily-only day) takes the same shared path, so the four lane shards always run.

- **Reddit subreddit RSS** (`COLLECT_REDDIT_RSS=true` by default): watches configured subreddits such as `LocalLLaMA`, `GithubCopilot`, `ClaudeAI`. Replaced by the OAuth `reddit-api` lane when `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` are set.
- **GitHub Security Advisories** (`advisory:ghsa`, v0.25.0): reviewed advisories for agent packages (`mcp`, `@modelcontextprotocol/sdk`, LangChain, LiteLLM, Claude Code, Codex, …; override with `ADVISORY_PACKAGES`), scored in the official lane.
- **Bluesky search** (`COLLECT_BLUESKY=true` by default): uses `api.bsky.app` public search.
- **Dev.to tags** (`COLLECT_DEVTO=true` by default): pulls tagged articles via the public API.
- **Lobsters RSS** (`COLLECT_LOBSTERS=true` by default): newest stories feed.
- **Optional X search** (`X_BEARER_TOKEN` secret): enables X/Twitter recent search without per-run manual work.
- **Optional RSS bridges** (`SOCIAL_FEEDS` variable): add stable RSS URLs for accounts or lists, for example a self-hosted RSSHub route.

Legacy Reddit search JSON remains behind `COLLECT_REDDIT=true` because GitHub Actions often receives HTTP 403. Prefer subreddit RSS instead.

One-time repository setup for full X coverage:

```text
X_BEARER_TOKEN=<repository secret>
X_SEARCH_QUERIES=AI agent,coding agent,MCP server
```

Optional RSS bridge example:

```text
SOCIAL_FEEDS=cursor-x=https://your-rsshub.example/twitter/user/cursor_ai
```

PyPI and Reddit rotation:

```text
COLLECT_PYPI=true
PYPI_PACKAGES=mcp,langchain,crewai,openai,anthropic
REDDIT_RSS_BATCH_SIZE=1
```

Collectors that fail repeatedly with zero successes are auto-disabled in `automation/collector-state.json`. Re-enable by editing that file or setting `DISABLED_COLLECTORS` (comma-separated collector names; takes effect immediately and merges with the JSON disabled list).

Refresh collectors locally without a model call:

```bash
python scripts/agent_radar.py source-refresh --task source-sweep --date 2026-07-02
```

Trigger GitHub Actions remotely (works from Cloud Agent environments where `workflow_dispatch` returns 403):

```bash
python scripts/agent_radar.py trigger cloud-agent --task daily --date 2026-07-02
python scripts/agent_radar.py trigger validate --date 2026-07-02 --require-chinese
```

These commands use `repository_dispatch`, which bot/integration tokens can call even when `gh workflow run` is blocked.

## Optional: OpenAI API Provider

If you later add an OpenAI API key, set:

```text
AGENT_RADAR_MODEL_PROVIDER=openai
OPENAI_API_KEY as a repository secret
OPENAI_MODEL=gpt-5.5
```

## Schedule

The workflow runs daily at `00:30 UTC`.

In automatic mode (`task=auto`):

| Day | Tasks added |
| --- | --- |
| Every day | `daily`, `source-sweep` |
| Sunday (`weekday==6`) | `weekly`, `promote-candidates` |
| Wednesday (`weekday==2`) | `promote-candidates` |
| Last day of month | `monthly` |

`weekly` and `monthly` use `FINAL_SYNTHESIS_MODEL` (default `openai/gpt-5-mini`). To verify in production before the calendar fires:

```bash
python scripts/agent_radar.py trigger cloud-agent --task weekly --date 2026-07-06
python scripts/agent_radar.py trigger cloud-agent --task monthly --date 2026-07-31
```

Reddit subreddit RSS uses `REDDIT_RSS_BATCH_SIZE=1` by default and fetches subreddits sequentially (1 second apart) to reduce HTTP 429 rate limits.

You can also run it manually from GitHub Actions with:

- `task=auto`
- `task=daily`
- `task=weekly`
- `task=monthly`
- `task=source-sweep`
- `task=promote-candidates`

## Safety

The runner is constrained by allowed file paths per task. It cannot update arbitrary files from model output.

The source health snapshot and run logs are written by the runner itself, not by model output.

It also runs:

```bash
python scripts/agent_radar.py ensure --date YYYY-MM-DD
python scripts/agent_radar.py bilingualize --date YYYY-MM-DD
python scripts/agent_radar.py brief --date YYYY-MM-DD
python scripts/agent_radar.py validate --date YYYY-MM-DD --strict-bilingual
python -m unittest discover -s tests
python -m py_compile scripts/agent_radar.py scripts/cloud_agent_runner.py scripts/radar_bilingual.py scripts/radar_collector_state.py
```

and an obvious secret scan before committing.

## Subscription-Only Mode

If you only have a ChatGPT/Codex subscription and no OpenAI API key, use the default GitHub Models provider. This gives the repository a true cloud-hosted scheduled model runner without needing `OPENAI_API_KEY`.

In subscription-only mode, the repo still works as:

- A Markdown-first radar workspace.
- A Codex Cloud/manual task target.
- A validated structure for daily, weekly, monthly, and source-sweep runs.
- A GitHub Actions CI project.

This mode may not have OpenAI Responses API web search. When live browsing is unavailable, the runner records that limitation in `research-log.md` and uses existing source lists and conservative follow-up gaps.

Avoid browser-login automation as a workaround. It is brittle, difficult to secure, and not appropriate for a public repository workflow.
