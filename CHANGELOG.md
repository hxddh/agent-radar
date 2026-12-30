# Changelog

## Unreleased

## v0.27.0 - 2026-12-30

The daily is now written from pages the runner has read, not from their titles.

### Changed
- **Read, extract, check, write (`scripts/radar_evidence.py`).** For each shortlisted link the runner fetches the page (plus the article an HN or Bluesky post links to, and OSV for GitHub advisories), asks the model for facts with verbatim quotes, and drops any fact whose quote is not in the page or whose number is not in the quote. The report is written from the surviving facts; a sentence that cites none, or adds a number, is removed.
- **New daily layout.** Up to five items in prose, short posts under "In brief", and links that could not be read under "Seen, not read". There is no minimum count, so a quiet day is short. Links covered in the last 14 days are not reported again. Older day blocks are unchanged.
- The candidate-recall, fixed-section and auto-added-bullet gates no longer apply to this path. If it fails or nothing survives the checks, the run falls back to the v0.26 title synthesis and says so in the run log. `EVIDENCE_DAILY: 'false'` in `cloud-agent.yml` switches back by hand.
- The daily no longer appends to `research-log.md`, field notes, watchlist or playbook; source-sweep, weekly, promote-candidates and monthly still do.

### Fixed
- Screening shards returned the same model-invented `scr-` id for different candidates; a repeated id is now replaced.
- A `Missing mainstream_product` or `Missing user_workflow` gap line made the whole day count as lacking that direction.
- `[... middle truncated for prompt budget ...]` was spliced into short published lines.
- A signal bullet swallowed the next section heading, which put `Freshness:` labels under the wrong section.
- HN link stories lost their thread URL, so screening attached unrelated threads.

### Known limits
- The checks catch invented claims, not omissions.
- Login-walled and script-rendered pages cannot be read and are only listed.

## v0.26.3 - 2026-10-07

Two findings from the Codex review of #104 and #109, both verified against the code before acting.

### Fixed
- **A 401 fell through the fallback chain (#109).** A 401 means the AI Gateway key itself is invalid, and every model in the chain is called with the same key, so falling back could never recover: it only added pacing delays and blamed the last fallback model for a credential error. 401 now stops the chain wherever it occurs; 403 and 404 (model unavailable to this account) still fall through.
- **`validate` was silent about days published with the 中文 degradation marker (#104).** `thin_chinese_day_labels()` skips marked days by default, and once the pooled month-wide check passes nothing else mentions them: `daily/2026-10.md` validated with no warning although 2026-10-03 and 10-04 shipped English-only. Marked days are now listed in their own warning (still a warning, never an error).

## v0.26.2 - 2026-10-07

Hotfix for a v0.26.0 regression. Three reports shipped with the 中文 degradation marker that the pre-v0.26 mirror path would have repaired: the dailies for 2026-10-03 and 10-04, and `weekly/2026-W40.md`.

### Fixed
- **A 403 on the primary model ended the chain.** v0.26.0 skipped a rejected model only on 404 or when it was a fallback; any other client error on the primary was treated as a bad payload. The Gateway account is on the free tier, which answers Claude Haiku 4.5 with `403 Free tier users do not have access to this model`. Haiku was the 中文 mirror's primary, so the call stopped there instead of reaching its GPT-5 Mini fallback. 401, 403 and 404 now mean "this model is unavailable to this account" and are skipped wherever they occur; other client errors on the primary still stop the chain.

### Changed
- Pins and code defaults name only models the free tier serves: the 中文 mirror is back on `openai/gpt-5-mini`, the synthesis fallback is `openai/gpt-5-nano`, the screening fallback is `google/gemini-2.5-flash-lite`. To use Claude Haiku 4.5, enable paid Gateway credits and put `anthropic/claude-haiku-4.5` first in the three workflow lines.

### Confirmed by the first week on v0.26 (2026-10-01 → 10-06)
- Every run committed. Daily-only days (10-02, 10-03, 10-06) now run the shared collection and four screening shards: candidate pools of 41, 53 and 49, against 8–14 on September's daily-only days.
- Cost: 40 GPT-5 Mini calls, 480k input / 207k output tokens in six days, about $2.7/month.

## v0.26.1 - 2026-10-02

Hotfix: the 2026-10-02 scheduled run was refused at the daily synthesis gate and committed nothing (#107).

### Fixed
- **Must-cover mentions living only in Radar Sweep were deleted before the gate.** The pre-sweep mainstream injector saw the model's section 7 mentions and repaired nothing; the deterministic sweep replacement then deleted the whole section (must-cover candidates are excluded from the deterministic lines by construction); the must-cover gate refused the report. The runner now re-runs the mainstream injector after the sweep replacement and refreshes the recall telemetry, so the direction quota and the must-cover gate judge the same repaired block.
- **Shape mismatches blamed the model.** Updates under a non-month path (or with empty block fields) left the injector and gate with no targets while recall, which scans unfiltered updates, still reported 1.0 — the same "candidates were dropped" error for a different cause. Daily results with updates but no day-block targets now fail fast with the actual shape problem.
- `mainstream_auto_added` telemetry accumulates across the pre- and post-sweep injections instead of keeping only the last call.

### Added
- `SweepClobberMustCoverTest`: 4 regression tests pinning the sweep-only-mentions repair, the fail-fast shape error, the empty-result skip, and the accumulating telemetry count.

### Not changed
- Recall thresholds, model routes, and synthesis prompts are untouched. Recall/gate view alignment and failure-run telemetry artifacts are deferred.

## v0.26.0 - 2026-09-30

Model routing review. The primary route stays `openai/gpt-5-mini`: about $2.6/month against the $4 budget, and the problems this cycle traced to the pipeline, not the model. What changes is everything around the primary.

### Fixed
- **Every call took the screening fallback chain.** `ai_gateway_fallback_models()` and `model_call_timeout()` decided a call's role by comparing the model name with `CHEAP_SCREEN_MODEL`. Since v0.23.0 pinned screening, research and synthesis all to `gpt-5-mini`, every call matched: synthesis fell back to Gemini 2.5 Flash Lite (the model that had failed the bilingual quality gate) instead of its own chain, and ran under the 300s screening timeout instead of 900s. Callers now pass `role="screen" | "synthesis" | "mirror"`; the name-based inference remains only for unlabeled calls.
- **An unknown fallback name ended the chain.** Any non-retryable HTTP status stopped `call_ai_gateway_model()`, so a retired or misspelled fallback model would have failed the call at that point. A 404, or any client error on a non-primary model, now marks that model dead for the rest of the call and moves on; a client error on the primary still stops the chain (the payload is the problem there).

### Changed
- Code defaults match the pinned workflow route (`openai/gpt-5-mini` for all three stages). They still named July's Nano / GPT-OSS 120B route, so dropping a workflow pin would have reverted silently.
- Fallback chains are pinned in `cloud-agent.yml` instead of read from repository variables, which had drifted from the file (the run log showed screening → Gemini Flash Lite and synthesis → GPT-5 Nano, neither matching the workflow default). New chains: synthesis `anthropic/claude-haiku-4.5 → openai/gpt-5-nano`; screening `anthropic/claude-haiku-4.5 → google/gemini-2.5-flash-lite`. The older models stay as last resort.

### Added
- `CHINESE_MIRROR_MODEL` (default `anthropic/claude-haiku-4.5`) for the 中文 mirror repair, falling back to `FINAL_SYNTHESIS_MODEL`. It runs only when a report's Chinese is thin; GPT-5 Mini's clearest weakness this cycle was omitting the Chinese entirely (10 of September's 27 dailies). Estimated under $0.5/month.

### Not verified
- The Gateway's model catalog was not reachable from the build sandbox, so the `anthropic/claude-haiku-4.5` slug is not confirmed. If the Gateway rejects it, the 404 skip above falls through to the next model; the run log's `Fallbacks:` line and the per-model token line will show which model served each call.

## v0.25.1 - 2026-09-30

Hotfix: the first two scheduled runs on v0.25.0 (2026-09-29 and 09-30) were discarded at the Validate step (#105).

### Fixed
- **A unit test called the live model.** `test_daily_without_cjk_chinese_publishes_with_marker` (added in v0.25.0) ran `apply_updates()` without stubbing `request_chinese_mirror()`. The Cloud Agent workflow runs the suite with `AGENT_RADAR_MODEL_PROVIDER` and `AI_GATEWAY_API_KEY` set, so the test made a paid gateway call, got real Chinese back, and failed its "no Chinese → marker" assertion. That failed Validate and dropped the run's output. PR CI missed it because `validate.yml` configures no provider.
- The mirror call is now stubbed. Checked the whole suite with a provider set and `urlopen` patched to raise: no test reaches the network (one did before).

### Note
- The discarded 2026-09-29 run did reach synthesis on v0.25.0. Its lead sources included the new Microsoft Foundry feed, a real Cursor blog post (the page filter) and no package-registry or long-tail repo links. That is one run and not yet an evaluation; the first committed run will be.

## v0.25.0 - 2026-09-29

Five weeks unattended (08-21 → 09-28) published 27 of 28 dailies and every weekly/monthly. This release is a review of what those reports were built from, and the review found the inputs were weaker than the dashboards said.

### Fixed
- **Dailies published English-only and no gate saw it.** `missing_chinese_substance_daily_block()` pooled every day in the month file and capped the requirement at 6 bullets, so from the 2nd of each month a day passed on its neighbours' Chinese. 10 of September's 27 days, 8 of August's and 5 of July's have no `### 中文` at all (telemetry agrees: cumulative `chinese_cjk_chars` did not move on those days). Only the 1st was really checked, and it was the one daily lost since v0.24 (2026-09-01, #103).
- The runner now checks each day block it writes on its own (`repair_daily_chinese_blocks()`), regenerates a thin day's mirror from that day's English (one call, the same path weeklies use), and publishes with `> 本期中文镜像未能生成` if that fails, instead of refusing. Untouched history is not rewritten. `validate` lists thin days as warnings; the whole-file error semantics are unchanged, so July's history does not turn CI red.
- **CDATA titles were deleted.** `strip_html()` treated `<![CDATA[...]]>` as one tag: all 72 cached `openai-blog` items and 36 of 39 `latent-space` items had empty titles, so the model saw bare URLs from OpenAI's own feed.
- **Daily-only days skipped the lane shards.** `main()` built the shared collection only for multi-task runs, so 14 of September's 27 dailies (the daily-only days) screened in one call with a pool of 8–14 candidates, against 42–65 on shared days. A lone screening task now takes the shared path.
- **Page collectors scraped navigation.** "Skip to content", "Contact Sales" and product hubs were 50–100% of items from several vendor pages and, being first in document order, used up the per-page limit. `page_link_candidates()` drops them and lists entries under the page's own path first.
- **HTTP 308 on Python 3.10.** The workflow's Python does not follow 308, so `e2b-blog` and `openrouter-announcements` were auto-disabled for moving. A redirect handler now follows 308 on GET.

### Changed
- Hacker News requires `HN_MIN_POINTS` (default 10). Newest-first with no floor was mostly 0-point posts: 891 cached items, 2.6% of September's citations.
- Repos from notes need `MIN_CONTEXT_REPO_STARS` (default 200) to earn a release collector, and `research-log.md` is no longer read for repos. Every cited long-tail repo was becoming a release collector, holding the non-default slots, hitting GitHub's rate limit, and feeding more long-tail citations back in (99 long-tail repos out-cited the 26 defaults, 138 to 119).
- Tags are fetched only when a repo has no GitHub releases; the separate `tag:` collectors are gone (half the release-lane API calls).
- The packages screening shard gets 35% of the window (`SCREENING_SHARD_CAP_RATIO`). Registries supplied ~17% of September's citations against ~7% for Anthropic, OpenAI and Google combined.
- General feeds (`aws-whats-new`, `producthunt`, `jetbrains-blog`, `meta-ai-blog`, Hugging Face blog) keep only agent-topic items.

### Added
- Feeds for Google AI, GitHub blog AI & ML, Microsoft Foundry and AWS Machine Learning. These URLs were added **unverified**: the build sandbox's network policy blocked them. Collector-state auto-disables any that fail.
- `advisory:ghsa`: reviewed GitHub Security Advisories for agent packages (`ADVISORY_PACKAGES` to override). Also unverified live: the comma-separated `affects` query is the documented form, but it was not exercised against the API.
- Optional Reddit app-only OAuth (`REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` secrets). When set, `reddit-api:<sub>` replaces RSS with fresh collector state; unset, nothing changes.
- `collect-status` separates collectors no run has touched in 7 days (`last_run` is now recorded). The "degraded" Google/Azure feeds it showed were July entries no longer configured, not live outages.

### Housekeeping
- Archived the one legacy `### Pass:` section from `research-log.md` to `research-log-archive/2026-09.md` via `corpus-audit --fix` (moved, not deleted).

### Known
- `weekly/2026-W36.md` still carries a correct degradation marker; backfilling it and the English-only days needs a model call and is not done here.
- The cost estimate for daily-only days on 4 shards is about +$0.6/month (≈$2.7 of $4). Per-day mirror repair adds about one call on thin days.

## v0.24.5 - 2026-08-21

Fixes a hole that v0.24.4 opened, found by an automated review on #101 and confirmed against the code before acting on it.

### Fixed
- **The marker could be cleared off a report with no Chinese at all.** v0.24.4 cleared it whenever `missing_chinese_substance()` returned False — but that function exempts reports under 10 substantive English lines outright, so it also returns False for a report whose 中文 half is empty. An update that shrinks the English body below that line would have stripped the warning from a genuinely untranslated report: exactly the silent English-only publish the marker exists to prevent, introduced by the fix meant to make the marker honest.
- `chinese_half_clears_floor()` decides the clear now: the 中文 half must reach `required_chinese_lines()` on its own. Verified across all three cases — English 5 / Chinese 0 keeps the marker, English 37 / Chinese 28 clears it, English 37 / Chinese 3 keeps it.
- The exemption itself is unchanged and still right for the publish gate; it just must not be read as "the Chinese is fine", which is what clearing the marker asserts.

## v0.24.4 - 2026-08-21

The v0.24.3 prompt fix moved the mirror from `regenerated 0 CJK line(s)` to `regenerated 6 CJK line(s), need 23` — real progress, still short. But the run exposed a worse problem than the shortfall.

### Fixed
- **A report was publishing a false statement about itself.** `monthly/2026-08.md` now passes the substance check on its own (English 37 / Chinese 28 / required 23, `missing_chinese_substance=False`) yet still carried `> 本期中文镜像未能生成`. Repair runs per update: an early update was genuinely thin and wrote the marker, later updates supplied the Chinese, and nothing ever revisited the claim. Beyond being untrue to readers, the marker permanently downgrades that file's `--require-chinese` check to a warning — so a real regression in it would no longer fail CI.
- `apply_updates` now clears the marker when the merged report passes on its own (`strip_chinese_degradation_note()`, counted as `chinese_mirror_marker_cleared`). A genuinely thin report keeps its marker.
- Cleaned the stale marker off the published `monthly/2026-08.md`.

### Known
- The mirror still returns 6 bullets where 23 are needed, so path A has succeeded once (the weekly) and fallen back twice (the monthly). The prompt now demands bullets and names the count; the next lever is one retry with the shortfall quoted back, not another blind prompt edit.
- Three of these test fixtures asserted nothing for two revisions: `- Signal {i}: x https://e.com/{i}` scores `substantive_english_lines = 0`, so the threshold under test was never reached. Fixed here; worth remembering that a passing bilingual test says little unless the fixture clears the substance floor.

## v0.24.3 - 2026-08-21

The v0.24.2 diagnostics paid for themselves on their first run. Both surfaces now publish, and the mirror's real failure mode is named.

- `weekly/2026-W34.md`: **path A succeeded** — `chinese_mirror_repaired=1`, 30,239 bytes / 24 URLs, 49 CJK lines against a requirement of 42, marker removed.
- `monthly/2026-08.md`: published (9,414 bytes, no longer a shell) but via the fallback, and the new diagnostic said exactly why: `中文 mirror for monthly/2026-08.md: regenerated 0 CJK line(s), need 17`.

### Fixed
- **The mirror prompt was asking for the one shape that scores zero.** `substantive_chinese_cjk_lines()` counts *bullet lines* carrying CJK; the prompt said "Write natural Simplified Chinese **prose**, not transliteration". Tested every mirror shape against the counter: bullets score, bullets under a heading score, a `## 中文` heading in the payload is harmless — only flowing prose scores 0, which is what the prompt requested. The prompt now requires `- ` bullets, one per English bullet, and says headings do not count.
- **The prompt never named the threshold.** The model had no way to know 17 lines were needed. `build_chinese_mirror_prompt()` now takes `required_lines`, derived from the merged report via `required_chinese_lines(substantive_english_lines(merged))`, and states it twice.

### Note
- The 2026-08-20 weekly failure is still not characterized — the diagnostics only fire on failure, and that run's mode has not recurred. The leading hypothesis remains that repair runs per-update rather than once per file (that run made 4 calls and repaired twice on partial merges; the successful ones make 3 and repair once). Not fixed here.

## v0.24.2 - 2026-08-20

The v0.24.1 verification run broke the deadlock — `weekly/2026-W34.md` went from a 1451-byte shell to 15,876 bytes with 11 URLs, the first weekly published since W30 and the first `weekly` entry in August's run log. But it published via the **fallback**, not the repair: `chinese_mirror_degraded=2`, `chinese_mirror_repaired=0`.

### Fixed
- The two failure modes shared one warning line, so the log could not say whether the mirror call came back empty or came back too thin — and those need opposite fixes. `request_chinese_mirror()` now names the keys the response actually carried when `chinese_block` is absent, and the degraded path records the CJK line count it achieved against the count required.

### Also fixed
- **A degraded report failed CI, and my v0.24.1 note about that was wrong.** I checked that `require_chinese` defaults to `False` in the CLI and concluded a labeled report would not block the commit — but `validate.yml` sets `REQUIRE_CHINESE=true` explicitly for push/PR ("the repo invariant"), so thin Chinese is a hard error there. I never ran `validate` against an actual degraded report. `chinese_substance_findings()` now routes a report carrying `CHINESE_MIRROR_DEGRADED_MARKER` to warnings even under `--require-chinese`; an **unmarked** thin report is still an error. The invariant exists to stop reports shipping English-only *silently*, and erroring on a marked one would discard the very report the marker belongs to.
- This was not only a CI-cosmetics problem: `cloud-agent.yml` runs `validate --tier full --require-chinese` on Sundays, so the 08-23 scheduled weekly would have failed its own validate step — the fix would have broken the run it was meant to rescue. Thursday's run passed only because `--tier daily` does not cover weekly files.
- The marker is now one constant (`radar_bilingual.CHINESE_MIRROR_DEGRADED_MARKER`) used by both the writer and the checker, with a test asserting they agree.

### Known
- Path A (mirror regeneration) has not yet succeeded in production. The run made 4 `gpt-5-mini` calls where a weekly normally makes 2, so both mirror calls were issued and returned valid JSON (a raising call logs a different warning, which is absent). The next weekly will say which of the two modes it is.

## v0.24.1 - 2026-08-20

The weekly/monthly publishing surface had been dead for a month: the last real weekly is W30 (late July), and `weekly/2026-W31|W32|W33.md` plus `monthly/2026-08.md` are all 1.4 KB template shells with zero URLs. Every one was lost to `report lacks substantive 中文 content with CJK text` (Issue #96, alerts on 08-02, 08-09, 08-15, 08-16).

### Fixed
- **A structural check gated the repair that a substance check demanded.** Reproduced: a rich English weekly gives `substantive_english_lines=31` against `required_chinese_lines=19`, while the shell's Chinese half holds 3 placeholder CJK lines, so `missing_chinese_substance` is true — but `ensure_bilingual_file_content()` returns early whenever `is_block_bilingual_format()` is true, which it is, because the file *has* `## English` / `## 中文` headings; they are simply empty. `bilingualize_report()` therefore never ran. And because the write was refused, the file stayed a shell and the next period repeated it — a deadlock, the same shape as the v0.19.4 period-boundary one.
- `repair_report_chinese_block()` now handles it in two stages. Unlike every other repair in this runner, the missing content is **not** something the runner holds — `bilingualize_report()` only emits empty `- 中文：` scaffolding and the repo is stdlib-only, so there is no offline translation. So it asks the model for the mirror (`request_chinese_mirror()`, one extra call on `FINAL_SYNTHESIS_MODEL`, ~6/month ≈ $0.15), and if that call fails or still falls short it publishes with `> 本期中文镜像未能生成` instead of raising.
- The degraded path deliberately does **not** dress up the measurement: a report published that way still reports `missing_chinese_substance = True`, and `chinese_mirror_repaired` / `chinese_mirror_degraded` land in telemetry. `validate` treats thin Chinese as a warning (`require_chinese` defaults false), so a degraded report does not block the commit.
- Daily day blocks are unaffected — they use the `### English` / `### 中文` day format, not the block-bilingual one, and their gate has not been failing. They still refuse.

## v0.24.0 - 2026-08-20

Sixteen days unattended (2026-08-04 → 08-20) published 15 of 20 dailies. All five losses were refusals where the runner held enough to repair (Issue #96).

### Fixed
- **Recall measured pool size, not model effort.** `compute_synthesis_recall_details()` divided by the entire merged screening pool, while `mainstream_recall` had long been bounded to what a day block can realistically cover. Restoring 4 screening shards in v0.22.1 grew the pool from ~16 to ~50 — so the pipeline working *better* pushed `weighted_recall` under `MIN_WEIGHTED_SYNTHESIS_RECALL` and voided the day: pool 8–12 scored 0.75–1.00, pool 45–50 scored 0.32–0.57. Recall is now measured over the diversified top-N the model was actually shown (`SCREEN_PROMPT_CANDIDATES`, default 20); a model that ignores screening still fails.
- **Radar Sweep needed a `#### 8.` anchor to exist.** When the model omitted section 8, the sweep was skipped entirely, leaving section 7 missing too — and the structure gate then refused for both. The sweep now appends when there is no anchor.
- **`ensure_daily_required_sections()`**: a missing canonical section is added with an explicit gap line and an `apply_warnings` entry instead of voiding the daily. Sections 7 and 8 are runner-owned; 1, 2 and 6 belong to the model, so the runner states plainly that they are missing rather than inventing content. A block missing **both** Lead Analysis and New Signals is genuinely degenerate and still refuses.

### Notes
- Measured cost for the month: **$1.95** against the $4 budget (49%) — the v0.23.0 estimate of $1.91 held.
- `model_discussion_signal_count` (v0.23.2) shows the model writes ~3 discussion bullets per daily on its own, not 0 as predicted. The discussion injector is topping up, not carrying the section.

## v0.23.2 - 2026-08-04

The first daily to exercise v0.23.0's discussion machinery (2026-08-03) worked — pool 46, 8 signals, `must_cover_missing=0`, `model_mainstream_recall=1.00`, Mini end to end — and exposed a claim in the v0.23.0 notes that is not true.

### Fixed
- **`discussion_signal_count` is not the honest pre-repair measure.** It is recorded by `audit_daily_depth()`, which runs *after* `inject_missing_discussion_signals()`. The 2026-08-03 daily shows `discussion_signal_count=3` with `discussion_auto_added=3`: the model wrote **zero** discussion bullets and the metric read as if it wrote three. `model_discussion_signal_count` is now captured before the injector, mirroring `model_mainstream_recall`, and the misleading sentence is corrected in `CHANGELOG.md`, `docs/release-v0.23.0.md`, and the injector docstring.

## v0.23.1 - 2026-08-04

Hotfix for the first scheduled run on v0.23.0 (Issue #93): `Task daily failed: Refusing daily update: high-confidence mainstream candidates were dropped (Cloudflare ...; QwenLM ...)`. The must-cover gate and `inject_missing_mainstream_signals()` use *identical* matching, so the injector had to have been a no-op — and it was, silently.

### Fixed
- **Injectors and gates disagreed about which field is authoritative.** `normalize_result_updates()` — which every gate reads through — uses `english_block`+`chinese_block` only when **both** are strings, falls back to `content`, and also reads the legacy `files` array. Each injector had its own guess. Two payload shapes lost the repair silently: `english_block` without `chinese_block` (injector writes a field nobody reads, and still returns `injected=1`), and `files` (no injector ever visited it). Reproduced both, then fixed by routing `inject_missing_mainstream_signals`, `inject_missing_discussion_signals`, `inject_deterministic_radar_sweep`, and `ensure_daily_accountability_lines` through one shared `daily_update_block_targets()` / `transform_daily_english_blocks()`. `strip_dead_citations()` now covers `files` too.
- Regression tests assert all four payload shapes reach the gate, that the 中文 block is never touched, and that non-daily/malformed entries are skipped.

## v0.23.0 - 2026-08-03

Three days of paid-screening data. The pool recovered (16 -> 44) but the 2026-08-03 daily published with `discussion_signal_count = 0` and 6 vendor families, and no gate fired. Investigating why found that all three daily direction quotas — the checks that enforce direction and the first-class status of social/discussion sources — had been effectively inert.

### Fixed
- **The social/discussion gate matched vocabulary, not coverage.** `DISCUSSION_SOURCE_MARKERS` mixes URL hosts with prose words including `"operator"`, `"discussion"`, and `"thread"`. The daily prompt asks every signal bullet for `- So what: <... for an operator ...>`, so `"operator"` appears in every block: the gate could not fail. It now requires a signal bullet citing an actual discussion host, the same test `discussion_signal_count` already used (both now share `bullet_cites_discussion_host()` so they cannot drift apart again).
- **`Missing <class>: none` counted as a declared gap.** The line means *nothing was missing*; read as a gap declaration it opened the escape hatch and simultaneously forced `has_discussion` to False. The two bugs masked each other. `GAP_DECLARED_NONE_RE` is anchored to end-of-line so a real gap that merely starts with the word ("`Missing mainstream_product: nothing shipped today.`") still counts.
- **`"gap" in text and "mainstream" in text` opened the mainstream and user hatches permanently** — section 8 is titled "Assessment & Gaps", so `"gap"` is in every block. A gap must now be an explicit `Missing <class>: <reason>` line (`declared_gap_lines()`).

### Added
- `inject_missing_discussion_signals()` adds up to 3 dropped discussion/field candidates to `#### 4. User Workflow & Field Notes`, mirroring `inject_missing_mainstream_signals()`. Without it the repaired gate would have *refused* the 2026-08-03 daily (screening had 10 discussion candidates, the block covered none) — repairing beats voiding a finished report. `discussion_auto_added` records the repair. (Corrected in v0.23.2 — see below.)

### Changed
- The whole model route moves to `openai/gpt-5-mini`. Measured from real token telemetry against the $4/month budget: **≈$1.91/month (48%)**; GPT-5 overruns it anywhere it is placed (105–129%). Synthesis left the free GPT-OSS 120B after it lost the 2026-08-02 weekly to `report lacks substantive 中文 content`. Every fallback target remains a free model, so a billing problem degrades quality instead of failing the run.
- Correction to the v0.22.1 note: screening is *not* output-tiny. Roughly 80% of its bill is output tokens.


## v0.22.2 - 2026-07-31

The v0.22.1 verification run showed the shard change working (pool 22 -> 36, signals 6 -> 7) but exposed two problems with the rest of it.

### Fixed
- **Shared screening's tokens were being discarded.** Screening runs in the preflight, before `run_task()`'s per-task reset. That reset carried the call count over via `preflight_screen_calls` but reset `token_usage` to `{}` — throwing away the usage of the exact stage that is moving to a paid model. Only 2 of 10 calls in the last run recorded any tokens. The preflight snapshot is now passed through and merged (`merge_token_usage()`).
- **A stale repo Actions variable kept screening on Nano.** `CHEAP_SCREEN_MODEL` was `vars.*`-driven, and a repository variable overrode the v0.22.1 default — the run's `models` list shows `openai/gpt-5-nano`, never Mini, so the paid upgrade never took effect. This is the same failure mode that cost v0.19.0 its collection breadth. The three primary models are now pinned in `.github/workflows/cloud-agent.yml`; the route is a budget decision and the repo must state what actually runs. Fallback chains stay `vars.*`-driven (they are free models either way).


## v0.22.1 - 2026-07-31

Spends the monthly model budget where telemetry says the quality is actually lost.

### Changed
- `SCREENING_SHARD_GROUPS` is hardcoded to `4` (four separate lanes). The v0.20.1 merge to `2` saved free-tier quota at the cost of roughly half the candidate pool, and the pool is what caps breadth. Cost is calls, not dollars. Hardcoded rather than `vars.*`-driven for the same reason as the collection knobs in v0.19.0: a stale repo variable silently undid the last such change.
- `CHEAP_SCREEN_MODEL` default moves to `openai/gpt-5-mini`. Screening is where the pool collapsed (95 -> 16) and is the cheapest stage to pay for — input-heavy, output-tiny. Synthesis stays on the free `openai/gpt-oss-120b`, whose `model_mainstream_recall` is now 1.00. The screening fallback chain is unchanged and still free, so a billing or quota problem degrades quality instead of failing the run.
- `docs/cloud-agent.md` records the route and why only screening is paid.


## v0.22.0 - 2026-07-31

The runner budgeted AI Gateway **calls**, never tokens, so a paid route had no way to show where a monthly spend went. Required before moving any stage off the free tier.

### Added
- `record_gateway_usage()` accumulates the `usage` block every Gateway response reports, per model (calls / input tokens / output tokens). Missing or zero usage is recorded as nothing rather than estimated.
- `token_usage`, `input_tokens`, and `output_tokens` are written to `automation/telemetry/YYYY-MM.jsonl`; the run log gains a per-model token line. Monthly spend is now `sum(input_tokens) x rate + sum(output_tokens) x rate` from real data.


## v0.21.4 - 2026-07-31

Follow-up to v0.21.3, from its first production run: the monthly emitted `### Weekly Coverage` twice — once per language — and both copies landed in the `## English` block, because the append fallback ignored the update's `within`.

### Fixed
- `append_section_block()` honors `within`: a new section is appended at the end of the block the update names, so the Chinese copy lands under `## 中文`. Without a `within`, a subsection still defaults to the end of the English block. Re-appending the same heading rewrites the copy already in that block instead of stacking a second one.
- `recover_section_target()` no longer escapes a `within` block that exists. The whole-file fallback could retarget a `## 中文` update onto the mirrored `## English` section, silently overwriting one language with the other; only a `within` the file does not have is dropped.
- `monthly/2026-07.md`: moved the duplicated Chinese `### Weekly Coverage` section out of the English block.


## v0.21.3 - 2026-07-31

Hotfix for the 2026-07-31 scheduled run (Issue #80): `Task monthly failed: Refusing to replace section: anchor not found: '### Weekly Coverage'`. The fifth run-voiding gate of the same family — the model named a section the month file does not have, and report files were excluded from the append fallback, so the whole monthly task was discarded. `prompts/runner-rules.md` had been promising the append behaviour to the model all along; it was only ever true for non-report files.

### Fixed
- `replace_section` with a missing anchor is now repaired rather than refused. `recover_section_target()` first retargets the update onto the one existing heading whose title matches (numbering, case, markup, and heading level ignored) — this covers the common `### 2. Watchlist Changes` → `### Watchlist changes` slip and a `within` block the file does not have. Only when nothing matches does the append fallback run.
- The append fallback now applies to weekly/monthly reports, preserves the anchor's own heading level (`### Weekly Coverage` stays a subsection), and inserts at the end of the `## English` block so a new English section no longer lands after the `## 中文` one.
- `daily/YYYY-MM.md` stays strict: only a `## YYYY-MM-DD` day-block anchor may be appended (equivalent to `append`, and still covered by the duplicate-day gate), and fuzzy anchor recovery requires a `within` day block, because every day block repeats the same `#### N.` titles.
- `prompts/runner-rules.md` now describes the real behaviour, including the daily exception.

## v0.21.2 - 2026-07-30

Fourth gate of the same class voided the daily (Issue #80): `missing user_workflow signal and no Gaps bullet named Missing user_workflow`. Free-tier models reliably omit these formatting contracts, and the runner already holds every fact they assert.

### Fixed
- `ensure_daily_accountability_lines()` writes the `- Coverage ledger:` line (from `source_status` + `SHARED_VENDOR_GAPS`, deterministic and sorted) and the `Missing user_workflow` / `Missing mainstream_product` gap lines into `#### 8. Assessment & Gaps` when the model omitted them — facts only, model content and the Chinese block untouched.

## v0.21.1 - 2026-07-30

### Fixed
- A dead citation URL now has the offending link stripped (`strip_dead_citations()`) instead of voiding the update; only a bullet left without any source raises.
- A duplicated `## Candidate inbox` heading in a `research-log.md` append is dropped and the bullets kept under the existing inbox.

## v0.21.0 - 2026-07-30

Two consecutive dailies (07-29, 07-30) were lost to `model_weighted_recall = 0.000` — the free-tier model dropped every MUST mainstream candidate.

### Fixed
- `inject_missing_mainstream_signals()` appends dropped MUST candidates to `#### 3. Mainstream Agent Progress` as bare labeled bullets and recomputes recall **before** the recall gates run, so the gates judge the repaired block.

## v0.20.3 - 2026-07-29

### Fixed
- The runner's day-heading regex was stricter than `radar_corpus_audit`'s, so a heading with a suffix passed the audit and then duplicated on merge (Issue #80). `ANY_DAILY_DATE_HEADING` now mirrors the audit pattern, `canonicalize_daily_headings()` normalizes suffixes, and `drop_shell_duplicate_day_blocks()` removes an ensure-created shell superseded by the real day block.

## v0.20.2 - 2026-07-28

### Fixed
- Two older screening-shard tests assumed the default shard count and broke under CI's `SCREENING_SHARD_GROUPS=2`; the value is now pinned explicitly in every shard test.

## v0.20.1 - 2026-07-28

Free-quota budget work: halve auxiliary call volume without dropping the daily cadence.

### Changed
- `auto_tasks()`: source-sweep runs Mon/Thu instead of daily, weekly and promote-candidates run Sunday only, monthly runs on the 15th and the last day of the month. The daily still runs every day.
- `SCREENING_SHARD_GROUPS` merges screening shards (workflow sets `2`), halving screening calls per run.

## v0.20.0 - 2026-07-27

Free-tier operating mode, after inference moved to the Vercel AI Gateway free models and the pipeline began failing on 429s and thin output. Per the standing constraint, the fix adapts the pipeline to weak free-tier output rather than restoring paid models.

### Added
- `inject_deterministic_radar_sweep()` generates `#### 7. Radar Sweep` from the full screening pool after the model responds, so breadth no longer depends on model output budget. `prompts/daily-update.md` tells the model to leave section 7 empty.
- `call_ai_gateway_model()` retries HTTP 429 across `AI_GATEWAY_429_ROUNDS` rounds honoring `Retry-After`, and paces all Gateway calls with a global `AI_GATEWAY_CALL_INTERVAL` floor.

## Unversioned - 2026-07-22 to 2026-07-27

The Vercel AI Gateway migration (PRs #69-#75) shipped between v0.19.5 and v0.20.0 without a version bump; recorded here so the route's history is not lost.

### Changed
- Replaced the OpenRouter inference path with the OpenAI-compatible Vercel AI Gateway endpoint and `AI_GATEWAY_API_KEY`.
- Switched the free-tier route to GPT-5 Nano for screening and audits plus GPT-OSS 120B for research and final synthesis. Gemini 2.5 Flash Lite is the low-cost, cross-provider fallback; DeepSeek and GLM are no longer in the active route.
- Renamed the active call-budget, fallback, run-log, and telemetry fields from OpenRouter-specific names to AI Gateway names.
- AI Gateway requests rely on the existing JSON-only prompt and strict parser instead of `response_format=json_object`, which DeepSeek V4 rejects through the Gateway.
- Added an explicit 32,768-token output ceiling and low-cost fallback recovery for HTTP 200 responses whose model content is truncated or otherwise invalid JSON.
- Normalize pure Markdown JSON fences before strict parsing so a valid fenced response does not spend a fallback call.
- Split fallback by workload: Flash Lite backs up Nano screening, while Nano backs up GPT-OSS synthesis after Flash Lite failed the weekly bilingual-content quality gate.
- A zero AI Gateway call budget now completes as a real dry run instead of failing the empty-update guard.

## v0.19.5 - 2026-07-18

Hotfix for the 2026-07-18 scheduled run (Issue #66): the daily was voided by the hard infra_primitive ≤2 cap — the model wrote 5 emerging-repo bullets in an otherwise rich day block, and the refusal threw away the whole daily (second loss to this gate class).

### Fixed
- The infra_primitive cap now hard-refuses only the degenerate case it was built for — an infra-flood day with **no real mainstream signal**. When mainstream coverage is present, exceeding the cap records an `apply_warnings` entry instead of voiding the update. Vendor-family/theme minimums, user_workflow quota, must-cover, and depth audits still guard direction.
- Note: the 2026-07-15 monthly bilingual refusal in the same alert thread needed no code change — the gate correctly rejected an English-heavy payload and the monthly recovered on later runs; current monthly passes the ratio (en=33/zh=31, floor 20).

## v0.19.4 - 2026-07-13

Hotfix for the first Monday scheduled run of ISO week W29 (Issue #64): the workflow's ensure step pre-creates the new week's report file from the template BEFORE the model runs, so the first weekly write of the period hit "Refusing full-file update for weekly/2026-W29.md" — the anti-clobber gate treated the empty template shell as existing content, deadlocking every period boundary (weekly on Mondays, monthly on the 1st).

### Fixed
- `report_is_template_shell()`: a report file containing only ensure-created scaffolding (headings, boilerplate, empty `- Field:` placeholder lines, no URLs) now counts as empty for the full-rewrite gates on daily/weekly/monthly files. Files with any real content remain protected. Regression test covers both directions.

## v0.19.3 - 2026-07-12

Third and final hotfix on Issue #59 — same class as the weekly fix, now on the daily: the verification run's daily task legitimately produced 75,349 chars (22k day block + ~76 Radar Sweep lines + research-log/sources updates, bilingual) and was refused by the 64k cap. The run also proved v0.19.2 works: the push succeeded through the union-merge/retry path and every other task's output was committed.

### Fixed
- `MAX_RESPONSE_CHARS` default 64k → **96k** for all tasks (matching weekly/monthly). Published content stays bounded by the 22k day-block append cap and the template/direction gates; the response cap only guards against runaway JSON. `runner-rules.md` updated.

## v0.19.2 - 2026-07-12

Second hotfix on Issue #59: the v0.19.1 verification run succeeded through every report task, then **lost its entire 11-file commit at the push step** — a concurrent push to main during the 33-minute run made `git pull --rebase` conflict in `research-log.md` / `storage-angle.md` and the job died.

### Fixed
- **`.gitattributes` with `merge=union`** for append-heavy content files (research-log, storage-angle, user-field-notes, playbook, sources, watchlist, daily/weekly/monthly reports, run logs): overlapping appends from a concurrent push now keep both sides instead of conflicting. Verified to apply during rebase. Screening JSON deliberately excluded (line union breaks JSON; write-once files).
- **Push retry loop** in the workflow commit step: up to 3 rebase+push attempts with backoff and `git rebase --abort` between attempts, instead of one attempt that discards the whole run on failure.

## v0.19.1 - 2026-07-12

Hotfix for the 2026-07-12 scheduled run (Issue #59): two independent failures.

### Fixed
- **`http.client.IncompleteRead` crashed the daily task**: a model response body cut mid-read is a transient transport failure, but only `URLError`/`HTTPError` were caught. The OpenRouter call loop, the citation liveness checker, and `github_repo_exists` now also catch `http.client.HTTPException` / `TimeoutError` / `OSError` and retry/degrade instead of crashing.
- **Weekly synthesis rejected at 69.9k chars**: `MAX_RESPONSE_CHARS` (64k) was sized for the daily; weekly/monthly aggregate a whole period of v0.19-width day blocks. The cap is now task-aware: daily keeps 64k, weekly/monthly get `MAX_SYNTHESIS_RESPONSE_CHARS` (default **96k**). `runner-rules.md` updated.
- Two regression tests: IncompleteRead falls through the fallback chain; the response cap is task-aware (246+2 tests pass).

## v0.19.0 - 2026-07-10

Funnel widening behind the v0.18 publishing surface, plus removal of stale CI variable overrides that were silently clamping collection.

### Fixed
- **Stale repo Actions variables were overriding the tuned workflow defaults**: the live env showed `MAX_COLLECT_SECONDS=60`, `MAX_SOURCE_WORKERS=12`, `MAX_RELEASE_REPOS=20` — the pre-v0.16 values — because `vars.*` took precedence over the raised fallbacks. These knobs are now hardcoded in the workflow (150 / 16 / 32); tuning lives in-repo.
- `reddit_subreddits_for_day` no longer returns duplicates when the batch size exceeds the subreddit list length.

### Changed
- Screening per-pass candidate quota 16 → **24** (`prompts/screening-schema.md`); merged ceiling across 4 shards rises 64 → 96.
- Screening pool `SCREEN_POOL_ITEMS` 400 → **560** — the four 130-item windows (520 capacity) were not being filled.
- Reddit RSS coverage: `REDDIT_RSS_BATCH_SIZE` 4 → **10** (code default + workflow) — every default subreddit polled every day; the 60% daily blind spot conflicted with social-first sourcing.
- Synthesis injection `SCREEN_PROMPT_CANDIDATES` 16 → **20** full candidates.
- Must-cover mainstream cap `MAX_MUST_COVER_MAINSTREAM` 3 → **5**.
- Radar Sweep pool injection `SCREEN_RADAR_SWEEP_LINES` 60 → **100** (96 merged − 20 injected can exceed the old cap).
- CLI version bumped to `0.19.0`.

## v0.18.1 - 2026-07-10

Hotfix for the first v0.18.0 live run (Issue #56): the daily task refused itself with "7 infra_primitive emerging bullets exceeds max 2" — the new `#### 7. Radar Sweep` one-liners (which legitimately list many `[infra_primitive]` items with github.com URLs) were being counted by the direction-quota gates as day-block emerging bullets.

### Fixed
- `strip_radar_sweep_sections()`: direction-quota gates (`validate_daily_direction_quota`, including the infra_primitive ≤2 cap, vendor-family/theme minimums, and mainstream/user checks) now evaluate the day block with Radar Sweep section bodies removed — the sweep is a listing surface, not signal bullets, so it neither violates the caps nor satisfies the minimums.
- `discussion_signal_count` likewise excludes Radar Sweep lines, so sweep entries citing Reddit/HN URLs cannot inflate the community-voice audit.
- Citation liveness, number checks, and freshness labeling still apply to the full text including the sweep.
- Regression test: a day block with 7 infra sweep one-liners passes the quota gate (`direction_infra_count` = 0) while the raw counter would exceed the cap.

## v0.18.0 - 2026-07-10

Publishing-surface restructure: the pipeline was already producing ~64 screened candidates per run, but the day block only surfaced ~10 bullets — breadth died between screening and publication, and no section carried cross-signal analysis. v0.18 makes the report as wide and as deep as the funnel behind it.

### Added
- **`#### 1. Lead Analysis`** (mandatory): 2–4 paragraphs of cross-signal narrative opening every day block — dominant storyline, connections between today's signals and active storylines/theses, and where the evidence conflicts. Audited: `lead_analysis_chars` telemetry with a thinness warning under 400 chars.
- **`#### 7. Radar Sweep`** (mandatory): one line per remaining fresh screening candidate (`- [class] title — one-line why | URL`). `compact_screening_for_prompt` now appends a "Radar Sweep pool" listing every merged candidate beyond the top-16 (whitespace-collapsed one-liners, `SCREEN_RADAR_SWEEP_LINES` default 60) so the synthesis model finally sees the whole funnel. Audited: `radar_sweep_count` telemetry with a warning under 8 lines.

### Changed
- Canonical daily template is now 8 sections (1 Lead Analysis, 2 New Signals, 3 Mainstream Agent Progress, 4 User Workflow & Field Notes, 5 Emerging Agents / Infra Primitives, 6 Storage / Infra Angle, 7 Radar Sweep, 8 Assessment & Gaps); mandatory set is 1/2/6/7/8. Coverage ledger moves to `#### 8. Assessment & Gaps`.
- New Signals target 4–6 → **6–8** (depth-audit warning threshold 4 → 5).
- Day-block append cap `MAX_DAILY_APPEND_CHARS` 14,000 → **22,000**; model response cap `MAX_RESPONSE_CHARS` 48,000 → **64,000** — the old caps could not fit 8 sections plus a full sweep.
- CLI version bumped to `0.18.0`.

## v0.17.0 - 2026-07-10

Scale screening by shards, not window size: the binding constraint had shifted from numeric caps to cheap-model attention per call.

### Changed
- **Four-lane sharded screening** (was two): `discussion` (social/reddit/HN, still first so dedup keeps community framing), `official-vendor` (official/feeds/expert/papers), `github-oss` (github + releases), `packages` (registries). Each shard gets its own full 130-item window and 16-candidate quota — up to 64 merged candidates per run from focused passes, instead of degrading selection quality with one oversized prompt.
- Screening pool (`SCREEN_POOL_ITEMS`) 240→400 — with four shards the windows can actually consume it.
- Synthesis injection (`SCREEN_PROMPT_CANDIDATES`) 14→16; screening candidate `why_it_matters` budget 120→160 chars.
- Cost note: up to 4 cheap screening calls per collection (was 2); `SCREENING_SHARDS=1` still restores the single-call path.
- CLI version bumped to `0.17.0`.

## v0.16.0 - 2026-07-10

Threshold audit release: remove every remaining cap that silently constrained breadth and coverage.

### Fixed
- **The screening pool was the dominant hidden funnel**: the shared collection pool was trimmed to the max task budget (120), so screening only ever saw ~15% of a ~780-item collection — every earlier screening-window raise operated inside that 120-item pool. Screening now draws from its own lane-balanced pool (`SCREEN_POOL_ITEMS`, default 240); per-task snapshots still trim to their own budgets.
- **Collection deadline**: `MAX_COLLECT_SECONDS` 60→150 and `MAX_SOURCE_WORKERS` 12→16 (workflow + code defaults) — the 60s wall with ~180 collectors and GitHub API throttling was truncating the expanded fleet.

### Changed
- Budgets: hard cap `MAX_PUBLIC_SOURCE_ITEMS` 200→300; daily 60→80; source-sweep/weekly 120→160; monthly 160→200.
- Screening: per-shard window (`MAX_SCREEN_SOURCE_ITEMS`) 110→130; screen prompt budget 40k→56k chars; candidates per screening pass 12→16 (merged up to 32); synthesis injection (`SCREEN_PROMPT_CANDIDATES`) 12→14.
- Reddit poll batch 3→4 of 10 subreddits per day.
- CLI version bumped to `0.16.0`.
## v0.15.0 - 2026-07-10

Community-voice share: discussion content from Reddit/HN/Bluesky/Lobsters/dev.to gets a guaranteed slice of the published report, not only of collection and screening.

### Added
- **Day-block community quota**: ≥3 discussion-sourced bullets per day block, 3–5 field reports in the User Workflow section, and community-first stories get full New Signals ("a heated HN/Reddit thread IS a signal"). The runner counts published discussion bullets (`discussion_signal_count`), warns below 3, and feeds the weekly By-the-Numbers trend (`discussion_signals_published`).
- **Discussion shard runs first** in sharded screening: merge dedup keeps the first occurrence per URL, so stories covered by both shards keep their community framing (official corroboration URLs still get attached).
- **Bigger discussion reserve in the synthesis top-N**: discussion-backed `user_workflow` slots 2→3 (of 12 injected candidates).
- CLI version bumped to `0.15.0`.

## v0.14.2 - 2026-07-10

### Fixed
- **Response cap raised 32k→48k chars**: the strong daily synthesis model plus the v0.11 depth spec legitimately produces ~40k-char JSON (bilingual day block + research-log updates); the 32k cap set before those changes rejected it. `runner-rules.md` updated.
- Partial-task-failure alert now appends the failed-task lines to the captured log so the alert issue quotes the actual failure instead of whatever test output was in the tail.
- CLI version bumped to `0.14.2`.

## v0.14.1 - 2026-07-10

Reliability fixes from the first v0.14.0 live run.

### Fixed
- **Empty model responses now retry the fallback chain**: the daily synthesis got a 200 with empty content from the provider and failed with "Model did not return valid JSON: "; empty content is now treated as transient like non-JSON bodies and error envelopes.
- **Partial task failures now alert**: the runner exits 0 when any task succeeds (so partial results commit), which meant a failed daily alongside a successful source-sweep never triggered the failure issue. A post-commit workflow step greps the runner log for failed report tasks and fails the job — after the commit — so the alert fires.
- `openrouter-announcements` page URL gains its trailing slash (HTTP 308 on first contact).
- CLI version bumped to `0.14.1`.

## v0.14.0 - 2026-07-10

Second ecosystem sweep: every established agent service and ecosystem layer named in the coverage audit is now collected, recognized, or explicitly query-covered.

### Added
- **Release tracking** (12 repos): OpenHands, Browser Use, Goose (Block), Continue, Roo Code, Zed, Letta, mem0, Langfuse, Pydantic AI, Mastra, smolagents. `release_repos_from_context` now guarantees the default list always fits regardless of a stale CI `MAX_RELEASE_REPOS` (code default 12→32, workflow fallback 20→32).
- **Feeds/pages**: Modal blog, Daytona blog, OpenRouter announcements, Meta AI blog, JetBrains blog (all official lane).
- **PyPI tracking**: pydantic-ai, mem0ai, langfuse, browser-use, smolagents.
- **Markers/families**: openhands, browser-use, goose, roo code, continue.dev, zed (anchored forms — bare "zed"/"modal"/"manus" would substring-match "analyzed"/"multimodal"/"manuscript"), lovable, bolt.new, manus, letta, mem0, langfuse/langsmith/braintrust, modal/daytona, openrouter, mistral, agentforce, pydantic-ai, mastra, smolagents; new vendor families openhands/browseruse/zed/appgen/manus/memory/evalops/sandbox-infra/openrouter/mistral count toward daily vendor breadth.
- **Queries**: HN/Reddit/Bluesky for OpenHands, Browser Use, Manus, Lovable, Zed, Roo Code.
- Prompts (`screening-schema`, `daily-update`) and `sources.md` name the full ecosystem; Manus/Genspark/Agentforce documented as query-covered until a first-party feed exists.
- CLI version bumped to `0.14.0`.

## v0.13.0 - 2026-07-10

Source-universe breadth: more of everything the radar reads, plus an expert-media lane.

### Added
- **Expert media lane** (`expert`, highest discussion-tier score weight 15): Simon Willison's weblog and Latent Space — fast, dense, pre-filtered agent coverage from individual analysts.
- **Infra vendor feeds** that sources.md promised but never collected: Supabase (`supabase-blog`), Fly.io (`flyio-blog`), Mistral (`mistral-news` page).
- **Discovery collectors**: GitHub Trending daily (`github-trending`, github lane) and Product Hunt feed (`producthunt`).
- **arXiv breadth**: cs.SE and cs.CR feeds join cs.AI — agent-coding and agent-attack papers live there.
- **Reddit breadth**: subreddit list 5→10 (adds ChatGPTCoding, cursor, AI_Agents, GithubCopilot, OpenAI) and default poll batch 1→3 per day (each subreddit now seen every ~3 days instead of every 10; workflow fallback updated too).
- CLI version bumped to `0.13.0`.

### Changed
- Budgets widened to carry the new sources: daily public source items 50→60, screening window (`MAX_SCREEN_SOURCE_ITEMS`) 80→110.

## v0.12.0 - 2026-07-10

Ecosystem-vendor coverage: Grok/xAI, Pi, Amp, Cursor, OpenCode, E2B, Vercel, Cloudflare and peers were either uncollected or collected-then-discarded as no-name infra.

### Fixed
- **Collected-but-discarded**: Vercel/Cloudflare/Amp collectors were healthy, but their items carried no mainstream-vendor score boost and screening classified them as `infra_primitive`. `MAINSTREAM_VENDOR_MARKERS` and `VENDOR_FAMILIES` now cover the agent ecosystem (grok/xai, vercel, cloudflare, e2b, ampcode, opencode, warp, factory.ai, raycast, windsurf, aider, cline, replit, devin, deepseek, qwen); the screening schema and daily prompt name them explicitly as mainstream.
- **`RELEASE_REPOS` replace→extend**: the CI repo variable silently replaced code defaults, so repos added in code never took effect. Env now extends the defaults.

### Added
- **New collectors**: `xai-news` (x.ai/news) and `e2b-blog` pages; GitHub release tracking for `anthropics/claude-code`, `sst/opencode`, `e2b-dev/E2B`, `vercel/ai`, `cloudflare/agents`, `cline/cline`, `Aider-AI/aider`, `google-gemini/gemini-cli`, `QwenLM/qwen-code`; HN/Reddit/Bluesky queries for Grok, OpenCode, E2B, Amp.
- **Zero-coverage vendor ledger**: `PRIORITY_VENDOR_FAMILIES` (openai, anthropic, google, github, cursor, xai, vercel, cloudflare, e2b, amp, opencode, china) are checked after every collection; families with zero items are injected into the daily prompt (must appear under Coverage ledger `missed=`), recorded as a warning, and counted in telemetry (`vendor_zero_coverage`). A promised vendor going dark is now a named gap, not a silent absence.
- CLI version bumped to `0.12.0`.

## v0.11.0 - 2026-07-10

Depth & coverage release, driven by the 2026-07-10 daily review: 3 New Signals, one-line why-it-matters, 1 storage bullet, 4 vendor families.

### Changed
- **Daily synthesis uses the strong model**: daily was routed to the research model while weekly/monthly got `FINAL_SYNTHESIS_MODEL` — the daily is the product; it now uses `[cheap, final]` like weekly. Depth was model-capped, not prompt-capped.
- **Wider synthesis window**: sharded screening merges up to ~24 candidates but only 8 were injected; `SCREEN_PROMPT_CANDIDATES` 8→12, `SCREEN_GAPS_IN_PROMPT` 3→4, mainstream reserve in the diversified top-N 2→3, daily append limit 10k→14k chars.
- **Timeout tiering**: cheap screen-tier calls now time out at `SCREEN_MODEL_TIMEOUT` (default 300s) instead of the blanket 900s that stretched one run past 50 minutes; synthesis keeps `MODEL_TIMEOUT` (900s).

### Added
- **Depth spec in the daily prompt**: New Signals target 4–6 with distinct vendors/themes; every signal adds a `- So what:` action line; concrete numbers/versions from the snapshot required; Storage / Infra Angle needs ≥2 bullets each with a `- Watch trigger:` line; benchmark/research candidates get full bullets.
- **Depth audit** (`audit_daily_depth`, warnings + telemetry only): `daily_signal_count`, `storage_angle_bullets`, `shallow_signal_bullets` (bullets missing 2+ of Why-it-matters/Evidence-strength/Source). Thin news days warn, never refuse.
- CLI version bumped to `0.11.0`.

## v0.10.4 - 2026-07-10

Resolve the must-cover vs freshness deadlock that refused the 2026-07-10 daily.

### Fixed
- Screening keeps resurfacing multi-day stories (they stay in the source snapshot), and the must-cover gate demanded today's daily re-cover them while the freshness rules correctly told synthesis not to re-report — the daily got refused either way ("high-confidence mainstream candidates were dropped (How Anthropic contains Claude...)"). MUST-cover candidates whose every evidence URL already appeared in a recent published day block are now skipped, in both the screening prompt injection and the validation gate (`must_cover_already_published` audit counter). Fresh stories are unaffected.
- CLI version bumped to `0.10.4`.

## v0.10.3 - 2026-07-10

Fixes from the first live 2026-07-10 auto run (caught by the new failure alert, issue #45).

### Fixed
- Secret scan false positive: slugs like `ask-copilot-for-a-repository-overview` and ids like `scr-ask-hn-...` matched `sk-[A-Za-z0-9_-]{20,}` mid-word and failed the run; the `sk-` pattern now requires a left boundary (both workflows). `run-output.log` also excluded in validate.yml.
- Mainstream recall over-strictness after sharded screening: the merged shard pool can double the high-confidence mainstream candidates, making `MIN_MAINSTREAM_RECALL=0.5` unreachably strict (0.444 refusal on 2026-07-10). The recall denominator is now capped at the top `2 × MAX_MUST_COVER_MAINSTREAM` (6) candidates by priority — what a day block can realistically cover — while the top-3 MUST-cover hard gate is unchanged.
- CLI version bumped to `0.10.3`.

## v0.10.2 - 2026-07-09

Failure alerting: failed Cloud Agent runs open (or comment on) a labeled GitHub issue instead of dying silently in the Actions tab.

### Added
- `Alert on failure` workflow step (`if: failure()`): creates or comments on an open issue labeled `cloud-agent-failure` with the run link, trigger event, and the last 40 lines of runner output — gate refusals (SystemExit messages) are quoted directly. One open issue per failure streak; close it after fixing and the next failure reopens the thread.
- Runner and Validate steps tee output to `run-output.log` (gitignored, excluded from the secret scan) so the alert can quote the failure tail.
- Workflow `issues: write` permission.
- CLI version bumped to `0.10.2`.

## v0.10.1 - 2026-07-09

Citation-source policy: cover the China ecosystem via official vendor pages; cite Simplified-Chinese media sparingly.

### Changed
- Removed the 机器之心 (jiqizhixin) RSS feed from default collectors; China-ecosystem coverage stays on official vendor pages (`qwen-blog`, `deepseek-news`) and query lanes.
- Simplified-Chinese media hosts (`SIMPLIFIED_CHINESE_MEDIA_HOSTS`) are deprioritized in source scoring (`SIMPLIFIED_CHINESE_MEDIA_PENALTY`) — a last resort, not banned; unique signals keep them with a `Source language: zh-CN` label and a follow-up for the official/English source.
- Prompts (`daily-update`, `runner-rules`) and `sources.md` document the citation rule.
- CLI version bumped to `0.10.1`.

## v0.10.0 - 2026-07-09

Audit-loop release: widen the screening funnel with lane shards, audit claims semantically, and make direction assets (open questions, watchlist, verification labels) move every week instead of piling up.

### Added
- **Sharded screening**: the preflight screening runs discussion sources (Bluesky/Reddit/HN) and official/repo sources as separate cheap-model passes and merges candidates (dedup by evidence URL) — the candidate pool effectively doubles and social items get a full screening pass instead of competing with the GitHub long tail. Env: `SCREENING_SHARDS` (default 2). Telemetry: `screening_shards`.
- **Claim audit**: an optional cheap-model pass compares each daily bullet against its cited snapshot title/note and labels clear semantic overreach (wrong availability status, misattribution) with `Claim audit: ...`. All source classes audited equally; labels only; fail-open on any error. Env: `CLAIM_AUDIT` (default on for openrouter). Telemetry: `claim_audit_flags`.
- **Corroboration queue**: unresolved verification labels (Number check / pending-official / Claim audit) from the last 14 days are injected into the weekly prompt as work items — resolve by finding the primary source, upgrading, or dropping. Telemetry: `corroboration_queue_size`.
- **Open Questions Delta**: radar.md's Open Questions are injected into the weekly prompt; the weekly records movement (resolved / new evidence / unchanged) under `### Open Questions Delta` (soft-checked post-apply). Telemetry: `open_questions_count`.
- **Watchlist staleness**: watchlist entries with no dated update in 21 days (or undated) are injected into the weekly prompt for refresh or deprioritization. Telemetry: `stale_watchlist_count`.
- CLI version bumped to `0.10.0`.

### Changed
- Prompts (`weekly-review`, `runner-rules`) document sharded screening, claim audit, and the direction-asset loop.

## v0.9.0 - 2026-07-09

Signal-depth release: verify claims (not just links), upgrade social/discussion evidence instead of demoting it, thread storylines across days, and make weekly trends telemetry-computed.

### Added
- **Social signal upgrades** (social stays first-class, never demoted): multi-platform coverage (≥2 distinct social hosts) is upgraded to Strong as multiple independent user reports (`social_multi_platform_upgraded`); social-sourced mainstream product claims get the matching official snapshot URL attached automatically (`social_official_attached`); `corroboration: pending-official` is informational only.
- **Number check**: significant numeric claims (money, %, k/m/b/t suffixes, magnitudes ≥1000) in day-block bullets are compared against the cited source's snapshot title/note; unmatched numbers get a `Number check: ... verify before trusting` label (`numeric_claims_flagged`). Applies to all source classes equally; never rejects. Env: `NUMBER_CLAIM_CHECK`.
- **Storyline continuity**: URLs covered on ≥2 recent days (14-day window) are injected into the daily prompt as ongoing storylines with day counts (`storylines_active`); repeats must carry the delta and `Freshness: follow-up`.
- **Weekly By the Numbers**: runner-computed weekly telemetry aggregates (vendor/theme coverage, mainstream recall, repeats labeled, dead citations blocked, numeric claims flagged, social candidates) with week-over-week deltas, injected into the weekly prompt; a missing `### By the Numbers` section is warned post-apply.
- **Candidate id hygiene**: `scr-` ids are now URL-canonical (same URL → same id regardless of retitles); research-log appends that re-add already-tracked URLs trigger a warning (`research_log_duplicate_urls`).
- **Breadth**: Hugging Face blog and 机器之心 (jiqizhixin) feeds; SWE-bench / agent-benchmark queries.
- CLI version bumped to `0.9.0`.

### Changed
- Prompts (`daily-update`, `weekly-review`, `runner-rules`, `screening-schema`) document number checks, social upgrade rules, storylines, and By the Numbers.

## v0.8.0 - 2026-07-09

Content-truthfulness and direction release: verify what the model cites, stop re-reporting old news, gate low-reputation repos, encode the storage thesis in scoring, and turn weekly/monthly reports into real synthesis.

### Added
- **Citation verification**: synthesis-emitted URLs not present in the collector snapshot/screening evidence are HTTP-checked; dead links (404/410) reject the update, unverifiable links get a warning. Telemetry: `citation_urls_checked/unreachable/unverified`. Env: `CITATION_VERIFICATION`, `CITATION_CHECK_MAX_URLS`.
- **CVE primary-source repair**: CVE mentions citing only aggregator sites get the canonical NVD link appended (`cve_primary_source_added`).
- **Repo reputation gate**: repo-only candidates whose GitHub owner matches the throwaway-account pattern (long concatenated words + trailing digits) are deferred with `risk_flags` and Weak evidence; single-repo-source candidates get a soft `risk_flags` marker for the promotion gate (`repo_reputation_demoted`).
- **Cross-day freshness**: URLs already covered in a day block within 14 days are auto-labeled `Freshness: follow-up (previously covered YYYY-MM-DD)` (`repeat_url_labeled`); published dailies now count as "already tracked" for the source-sweep skip.
- **Canonical daily template**: English day blocks must use the fixed 6-section template (New Signals / Mainstream Agent Progress / User Workflow & Field Notes / Emerging Agents & Infra Primitives / Storage & Infra Angle / Assessment & Gaps). Env: `STRICT_DAILY_SECTIONS`.
- **Coverage ledger**: `Assessment & Gaps` must carry `- Coverage ledger: checked=...; missed=...`; Gaps escape hatches only count when the ledger is present (env: `REQUIRE_COVERAGE_LEDGER`). The runner injects the collector lanes actually checked into the daily prompt.
- **Weekly Thesis Scorecard**: new weeklies must rate every radar.md thesis (↑/→/↓ + strongest evidence + counter-evidence) and include at least one Signal vs Counter-signal pair; later passes that drop the sections get a warning.
- **Monthly aggregation**: monthlies must include `### Weekly Coverage` referencing each ISO week; `auto_tasks` now also runs monthly on day 15 so the file stops being a day-1 seed.
- **Thesis-aligned scoring**: storage/containment/cost-economics keywords boost source scores; extend via `automation/thesis-keywords.json`.
- **China + storage/market source lanes**: DeepSeek/Qwen/Trae queries and `qwen-blog`/`deepseek-news` pages; MinIO/AWS-storage/Cloudflare feeds; extend query pools without code via `automation/source-queries.json`.
- CLI version bumped to `0.8.0`.

### Changed
- `radar.md` thesis cleanup: merged former theses 7/8/9 into one memory+KB+MCP thesis, added agent containment/security and agent cost economics theses (see Changed Thesis 2026-07-09).
- Prompts (`daily-update`, `weekly-review`, `monthly-review`, `runner-rules`, `screening-schema`) document the new truthfulness gates.
- `sources.md` adds the China coding-agent lane and the storage & market lane.

## v0.7.11 - 2026-07-09

Reserve discussion/social slots in the shared source pool and screening injection so Bluesky/Reddit/HN survive GitHub long-tail crowding.

### Added
- Discussion lane floor in `select_scored_items_with_lane_balance` (`DISCUSSION_LANE_FLOOR_RATIO` / `DISCUSSION_LANE_FLOOR_MIN`).
- Shared collection pool and screening compact list use lane balance (not pure score cut).
- Screening diversify prefers discussion-backed `user_workflow` before generic user notes.
- Telemetry: `discussion_lane_reserved`, `screening_actionable_user`.
- CLI version bumped to `0.7.11`.

### Changed
- Prompts tell the model to promote snapshot Bluesky/Reddit/HN URLs into candidates or Gaps.
- Daily refusal for missing user_workflow mentions screening actionable-user count when present.

## v0.7.10 - 2026-07-09

Treat social/discussion platforms as first-class radar sources: label instead of demote, boost scoring, and require coverage when screening found discussion candidates.

### Changed
- Removed social-only MUST demotion; social/discussion candidates are labeled (`evidence_basis`) and kept eligible.
- Raised Bluesky/Reddit/HN lane scores and discussion keyword weights in source scoring.
- Daily synthesis must cover labeled social/discussion candidates (or Gaps: `Missing social/discussion`).
- Prompts emphasize keeping field reports/threads with Evidence strength labels.
- CLI version bumped to `0.7.10`.

### Added
- Telemetry: `social_discussion_labeled`, `direction_social_discussion`.

## v0.7.9 - 2026-07-09

Content quality / breadth follow-up: demote social-only mainstream, stop counting GitHub repos as user_workflow, require multi-vendor/theme breadth, and warn when day replaces drop Strong official URLs.

### Added
- Social-only mainstream demotion (Bluesky/Reddit/X/HN cannot be MUST/high without official corroboration).
- Reclassify GitHub/PyPI `user_workflow` candidates to `infra_primitive`.
- Daily breadth gate: ≥2 vendor families and ≥2 themes (security/eval/orchestration/MCP/user-ops), or Gaps.
- Soft warning when a day `replace_section` drops prior official URLs.
- Telemetry: `social_only_demoted`, `user_repo_reclassified`, `vendor_families_covered`, `breadth_themes_covered`.

### Changed
- Prompts document social-only / repo-as-user / breadth / preserve-strong-URL rules.
- CLI version bumped to `0.7.9`.

## v0.7.8 - 2026-07-09

Screening/synthesis quality: stop collapsed relevance scores, demote star-count "mainstream", and require actionable user_workflow detail.

### Added
- Repair path when every screening `relevance_score` collapses to the same value (re-derive 1–10 from confidence/class/evidence).
- Star-hype demotion: GitHub-only repos sold on star counts are not MUST-cover mainstream product deltas.
- Stricter daily user_workflow gate: require actionable operator markers (scenario/pain/trick/command) or an explicit Gaps bullet.
- Telemetry: `screening_scores_repaired`, `star_hype_demoted`.

### Changed
- `prompts/screening-schema.md`, `prompts/daily-update.md`, `prompts/runner-rules.md` document score spread, star≠delta, and actionable user evidence.
- CLI version bumped to `0.7.8`.

## v0.7.7 - 2026-07-09

Freshness follow-up: auto-label unlabeled month-named roundups instead of discarding the whole daily update.

### Changed
- Daily synthesis auto-inserts `Freshness: stale-roundup` on unlabeled `Month YYYY releases` bullets, records an apply warning, then re-checks.
- CLI version bumped to `0.7.7`.

## v0.7.6 - 2026-07-09

Raise default `MAX_RESPONSE_CHARS` so bilingual daily JSON with must-cover mainstream is not rejected before apply.

### Changed
- Default `MAX_RESPONSE_CHARS` 16k → 32k (override still via env).
- `prompts/runner-rules.md` documents the 32k response budget.
- CLI version bumped to `0.7.6`.

## v0.7.5 - 2026-07-09

Hotfix: daily `replace_section` bodies that still include `## YYYY-MM-DD` no longer create duplicate day headings after merge.

### Fixed
- Strip day-heading wrappers from daily `replace_section` content (and from coerced duplicate appends) before merge.
- Refuse daily updates that would leave duplicate `## YYYY-MM-DD` headings after apply.
- CLI version bumped to `0.7.5`.

## v0.7.4 - 2026-07-09

Daily synthesis recall and freshness follow-up: force high-value mainstream into the day block, weight recall by signal class, and reject unlabeled stale roundups.

### Added
- Must-cover gate: top high-confidence `mainstream_product` screening candidates (security first) must appear in New Signals/Mainstream or be named under Gaps.
- Weighted synthesis recall (`MIN_WEIGHTED_SYNTHESIS_RECALL`, default 0.35) and mainstream recall (`MIN_MAINSTREAM_RECALL`, default 0.5).
- Freshness gate: month-named roundups such as `June 2026 releases` require `Freshness: stale-roundup` (or research-log only).
- Telemetry: `weighted_synthesis_recall`, `mainstream_recall`, `must_cover_mainstream`, `must_cover_missing`, `stale_roundup_count`.

### Changed
- Screening prompt injection lists MUST-cover mainstream before diversified top candidates.
- Candidate matching uses ids, evidence URLs, and stricter title tokens for must-cover checks.
- `prompts/daily-update.md`, `prompts/runner-rules.md`, and `prompts/screening-schema.md` document must-cover and freshness rules.
- CLI version bumped to `0.7.4`.

## v0.7.3 - 2026-07-09

Direction and breadth correction: stop collapsing daily reports into GitHub infra-parts lists.

### Added
- Screening `signal_class` taxonomy: `mainstream_product | user_workflow | infra_primitive | research | noise`.
- Direction-diversified screening prompt injection (prefer mainstream/user before infra).
- Daily direction quota gate: require a mainstream signal **or** `Missing mainstream_product` gap; require a user-workflow signal **or** `Missing user_workflow` gap; cap infra emerging bullets at 2.
- Telemetry fields: `screening_signal_classes`, `direction_mainstream`, `direction_user_workflow`, `direction_infra_count`, `direction_gaps_present`.

### Changed
- Source queries and scoring rebalanced toward official changelogs, vendor blogs, and user/workflow evidence; zero-star infra README noise is penalized.
- Default changelog coverage adds Microsoft Azure AI feed plus Google Developers / OpenAI index pages.
- `prompts/daily-update.md`, `prompts/runner-rules.md`, and `prompts/screening-schema.md` document the direction quota.
- CLI version bumped to `0.7.3`.

## v0.7.2 - 2026-07-08

Resilience follow-up: `promote-candidates` no longer discards the whole task when the model emits a `replace_section` update whose anchor does not exist — the same wholesale-rejection anti-pattern fixed for daily reports in v0.7.1.

### Changed
- CLI version bumped to `0.7.2`.

### Fixed
- **`promote-candidates` failed whole-task when the model used a `replace_section` anchor that didn't exist** (e.g. `## - **ruvnet/ruflo**` — a heading prefix glued onto a bullet for a *new* agent). It now falls back to appending a clean new section (heading normalized from the anchor) on non-report files, records an `apply_warnings` entry, and no longer discards the promotion. Report files (daily/weekly/monthly) stay strict. `prompts/runner-rules.md` now tells the model to use `append` with a full `## AgentName` heading for new watchlist entries and reserve `replace_section` for existing headings copied verbatim.

## v0.7.1 - 2026-07-08

Fixes a daily-report regression surfaced after v0.7.0: rich daily reports were being discarded wholesale and committed as empty template shells. Verified against a live `daily` run that wrote a real 2026-07-08 report (changed=3) where the previous scheduled run had failed.

### Changed
- CLI version bumped to `0.7.1`.

### Fixed
- **Daily reports were silently discarded when slightly over the compactness heuristics.** The daily signal-section-count and per-section-URL caps used to `raise SystemExit`, throwing away the entire (good) daily report and leaving an empty `ensure` template shell — which the v0.7.0 per-task isolation then committed on a green run, so it looked like "nothing was gathered." The caps are now advisory (recorded in run-log/telemetry `apply_warnings`) and the content is written; the section cap is raised 8→20 and the per-section URL cap 3→12 to match the multi-pass daily format.
- New `agent_radar.py prune-empty-daily` command (run in `cloud-agent.yml` before commit) removes a daily day block that is still an empty template shell, so a failed/empty daily task no longer commits a blank day. Purged the already-committed empty `2026-07-07` and `2026-07-08` shells.

Hardening release: fixes the verified architecture/code review findings (data-loss guards, collector state machine, cloud runner, CLI, CI) and repairs source collection (GitHub secondary-rate-limit throttle, RDF/attributed feed parsing, arXiv endpoint, browser UA, default vendor coverage). Verified against a live `source-sweep` run that turned the previously-failing cloud-agent workflow green and cleared the GitHub/reddit/bluesky collector errors.

### Fixed
- **Data-loss guards**: `corpus-audit --fix` now archives only `### Pass:` blocks instead of everything after the first one (the canonical `## Candidate inbox` and later sections are preserved); the bilingual converters no longer silently drop unpaired bullets, prose, narrative paragraphs, or trailing sections, and fall back to the original content if a rewrite would lose any URL, word, or CJK character.
- **Collector state machine**: a single transient 404 no longer permanently rejects a repo (three consecutive with no success are required); a later success recovers a rejected repo; intermittently-flaky collectors are no longer permanently disabled (`degraded_runs` resets on success); permanent errors on a previously-healthy collector now back off; `collector-state.json` writes are atomic with a `.bak` fallback so a killed run cannot wipe history.
- **Cloud runner**: `truncate_keep_ends` respects small prompt budgets (no longer returns the whole string when the tail is zero); `replace_section` bounds its anchor search to the `within` section so it cannot corrupt the other language block; a null `message.content` and non-JSON/error-envelope 200 responses degrade gracefully; one collector's unexpected exception or the collection timeout no longer aborts the run or penalizes never-started collectors; `source-health.md` is written on the shared/auto path; the screening artifact is written in single-task mode; feed URLs are whitespace-sanitized before entering the prompt; per-task failures are isolated so one bad task no longer discards its siblings' work.
- **CLI**: `init --force` no longer overwrites `CHANGELOG.md`, `prompts/`, `automation/`, `docs/`, or short curated files; `ensure_reports` honors its `root` argument; `trigger validate` and `today()` use the current UTC date instead of a hardcoded one; day-heading checks are line-anchored; `warn_weekly_sparse` counts `###` sections; `github_token` handles a missing `gh`; `release-draft` creates `docs/` and stops at the next version heading.
- **CI**: `cloud-agent.yml` commits new/untracked files (`git status --porcelain`); `validate.yml` strict-bilingual / require-chinese flags actually take effect on dispatch and the hardcoded validation date is removed; dispatch inputs are passed through env instead of interpolated into the shell; `release.yml` refuses to publish a non-existent tag.
- **Reports**: `daily/2026-07.md` day blocks are chronological and the duplicate `2026-07-02` heading is relabeled; empty `Sources:` fields are filled from real URLs or removed; `weekly/2026-W28.md` is disambiguated against W27 and its unverifiable item is downgraded; monthly field stutters and a `Curser`→`Cursor` typo are fixed.

### Added
- GitHub API throttle (`GITHUB_API_MIN_INTERVAL`, default 0.5s) that spaces `api.github.com` calls across the concurrent collector pool so the search/release/tag lanes stop hitting GitHub's secondary (burst) rate limit, which returned 403 even with a valid token.
- Broader official source coverage enabled **by default** in `cloud-agent.yml` (no repo variable needed): Google Developers, Hugging Face, AWS What's New, and Vercel feeds, plus Devin, Replit, Warp, Cloudflare, Factory, Amp, and Raycast changelog pages; `CHANGELOG_FEEDS`/`CHANGELOG_PAGES` repo variables still override. Documented in `docs/cloud-agent.md`.
- `tests/test_review_fixes.py` pinning the above behaviors (archiver preservation, collector recovery, bilingual content preservation, small-budget truncation, `within`-bounded replace, `init --force` protection, GitHub throttle, attribute-bearing feed parsing).

### Changed
- CLI version bumped to `0.7.0`.

### Fixed (source collection)
- Feed parser now splits on `<item>`/`<entry>` **with attributes or namespace prefixes**, so RSS 1.0/RDF and namespaced Atom feeds are parsed instead of silently collecting zero items; feed/page/reddit requests use a browser-compatible User-Agent to reduce 403 blocks.
- arXiv feed URL moved from the deprecated `export.arxiv.org/rss` (which returned no parseable items) to `rss.arxiv.org/rss`.
- Verified against a live `source-sweep` run: GitHub search/release/tag lanes went from 14+ errored collectors to **zero** (throttle fixed the 403 secondary rate limit), reddit RSS and Bluesky recovered, and the vendor pages plus Hugging Face / AWS / Vercel feeds all resolved. The Google Developers Blog feed URL 404'd and was removed from the defaults.

## v0.6.0 - 2026-07-03

### Added
- **采集韧性 (v0.5.13)**: collector `degraded` status with exponential backoff; permanent vs transient error classes; RSS fallbacks for disabled page collectors; priority-lane floor (40% official/github/github-release) in source trimming; `lane_coverage` / `breadth_degraded` telemetry; `collect-status --json`.
- **知识卫生 (v0.5.14)**: single `## Candidate inbox` enforcement; reject `### Pass:` appends; `corpus-audit` and `--fix` (archive Pass sections); post-apply synthesis gates (`synthesis_recall`, daily signal/URL limits, no `radar.md` on daily); screening candidate `id` fields.
- **双语降本 (v0.5.15–0.6.0)**: asymmetric bilingual rules (English detail, concise Chinese); daily `english_block` / `chinese_block` JSON; lighter daily Chinese substance gate; tiered `validate --tier daily|full` (Sunday full in CI); bilingual char telemetry.

### Changed
- `prompts/runner-rules.md` and `prompts/screening-schema.md` updated for v0.6.0 gates.
- Cloud-agent workflow uses tiered validate (weekday daily, Sunday full).
- CLI version bumped to `0.6.0`.

## v0.5.12 - 2026-07-03

### Added
- Screening artifacts at `automation/screening/YYYY-MM-DD.json`; main prompts inject a compact top-N summary only.
- `MAX_RESPONSE_CHARS` (default 16k) rejects oversized model JSON before apply.
- `MAX_DAILY_APPEND_CHARS` (default 10k) rejects oversized daily day-block appends.
- `SKIP_SOURCE_SWEEP_WHEN_STALE` (default true) skips source-sweep when screening has no new actionable candidates.
- `brief --json` for machine-readable status without LLM calls.
- `skills/agent-radar/SKILL.md` for external agent integration.

### Changed
- Screening schema caps: 12 candidates max, 120-char `why_it_matters`.
- `runner-rules.md` documents response and daily append size limits.
- CLI version bumped to `0.5.12`.

## v0.5.11 - 2026-07-02

### Added
- Preflight shared screening in `main()` before the task loop (compact scored items, no audit overwrite).
- `prompts/screening-schema.md` for Flash screening JSON (removed from `runner-rules.md`).
- `sources.md` context slicing for daily/source-sweep (`SOURCES_CONTEXT_CHARS`, default 6k).
- Daily append guards: exact `## YYYY-MM-DD` headings only; reject duplicate day blocks.
- Daily context injects the **latest** exact `## YYYY-MM-DD` block when duplicates exist.

### Changed
- Daily reports: at most 3 public URLs per signal bullet (extras go to `research-log.md`).
- CLI version bumped to `0.5.11`.

## v0.5.10 - 2026-07-02

### Added
- Shared source collection scores once and pre-trims to the max per-task budget for the run.
- Startup warning when `MAX_PUBLIC_SOURCE_ITEMS` overrides per-task code defaults.
- `brief` notes missing prompt telemetry and unset-vars recommendation.

### Changed
- `collect_public_sources_from_cache()` skips re-scoring and duplicate cache writes on shared pools.
- CLI version bumped to `0.5.10`.

## v0.5.9 - 2026-07-02

### Added
- Explicit rejection of legacy `files[]` rewrites on existing daily/weekly/monthly reports.
- Screening JSON shape documented in `prompts/runner-rules.md`.
- Workflow exposes `RESEARCH_LOG_CONTEXT_CHARS` and `WATCHLIST_CONTEXT_CHARS`.

### Changed
- `prompts/weekly-review.md` and `prompts/monthly-review.md` aligned with slim context profiles.
- `docs/subscription-mode.md` documents weekly/monthly Flash screening route.
- Compact one-line screening JSON template in `build_screen_prompt()`.
- CLI version bumped to `0.5.9`.

## v0.5.8 - 2026-07-02

### Added
- Global prompt budget: reserve source/screening block space before truncating repository context.
- Weekly/monthly two-stage OpenRouter route (Flash screening + synthesis model) by default.
- Compact watchlist context index for daily/weekly/monthly (`WATCHLIST_CONTEXT_CHARS`, default 6k).
- Weekly/monthly slim context: skip playbook, storage-angle, and user-field-notes from reads (still writable).
- `replace_section` optional `within` anchor for bilingual weekly/monthly subsections.
- Source-sweep and promote-candidates task gates moved to `prompts/runner-rules.md`.

### Changed
- Compact public source snapshot header (lane summary on one line).
- CLI version bumped to `0.5.8`.

## v0.5.7 - 2026-07-02

### Added
- Runner rejects `full` updates to existing `weekly/YYYY-Www.md` and `monthly/YYYY-MM.md` files; models must use `replace_section`.
- Weekly `replace_section` example in `prompts/runner-rules.md`.

### Changed
- CLI version bumped to `0.5.7`.

## v0.5.6 - 2026-07-02

### Added
- Daily slim context profile: reads `sources`, `radar`, `agent-watchlist`, `research-log` only (playbook/storage/user-field-notes remain writable).
- Weekly context injects this ISO week's `daily/YYYY-MM.md` day blocks.
- `INCLUDE_RUNBOOK_CONTEXT` toggle (default false).

### Changed
- `automation/runbook.md` excluded from default model context.
- Docs recommend leaving `MAX_PUBLIC_SOURCE_ITEMS` unset for per-task defaults (daily 50, sweep 120).
- CLI version bumped to `0.5.6`.

## v0.5.5 - 2026-07-02

### Added
- Runner rejects `full` updates to existing `daily/YYYY-MM.md` files; models must `append` new `## YYYY-MM-DD` day blocks.
- Test coverage for daily append-only enforcement.

### Changed
- `prompts/runner-rules.md` documents enforced daily append-only policy.
- CLI version bumped to `0.5.5`.

## v0.5.4 - 2026-07-02

### Added
- `prompt_budget_ratio` and `prompt_budget_warning` in telemetry and run logs.
- `brief` command shows recent cloud-agent telemetry (prompt/context/output chars).
- Compact evidence/promotion rules in `prompts/runner-rules.md`.
- `MAX_SCREEN_PROMPT_CHARS` cap (default 40k) for screening prompts.

### Changed
- `docs/maintenance.md` excluded from model context by default (`INCLUDE_MAINTENANCE_CONTEXT=false`).
- Workflow exposes `MAX_CONTEXT_FILE_CHARS`, `CONTEXT_SLICING`, `SHARED_SCREENING`, `INCLUDE_MAINTENANCE_CONTEXT`, `MAX_SCREEN_PROMPT_CHARS`.
- CLI version bumped to `0.5.4`.

## v0.5.3 - 2026-07-02

### Added
- `prompts/runner-rules.md`: shared JSON schema, bilingual gates, safety rules, and daily `append` / watchlist `replace_section` examples.
- Injected `runner-rules.md` into all task contexts via `TASK_CONTEXT_BASE`.

### Changed
- `build_prompt()` defers static rules to `runner-rules.md` (smaller dynamic prompt shell).
- Trimmed duplicate bilingual/update rules from `prompts/daily-update.md`, `weekly-review.md`, and `monthly-review.md`.
- CLI version bumped to `0.5.3`.

## v0.5.2 - 2026-07-02

### Added
- Smart context slicing: daily task injects only today's `## YYYY-MM-DD` block; `research-log.md` keeps intro, candidate inbox sections, and recent tail.
- Shared screening cache across `auto` workflow tasks (one Flash screen per run when collection is shared).
- `CONTEXT_SLICING` and `SHARED_SCREENING` env toggles; telemetry field `shared_screening`.

### Changed
- Daily context skips `weekly/{week}.md` injection (file remains writable).
- CLI version bumped to `0.5.2`.

### Fixed
- `call_openrouter()` now applies screening results to the main prompt instead of discarding them.

## v0.5.1 - 2026-07-02

### Fixed
- Daily block conversion now preserves `What happened` / `Why it matters` field structure and Chinese source index.
- `weekly/2026-W27.md` malformed sources, truncation, and superseded banner; added per-agent sources.
- `weekly/2026-W28.md` Docker URLs (500K+ pulls), official Apple/AWS corroboration, Chinese executive summary alignment.
- `monthly/2026-07.md` seed title clarity and representative source URLs.
- `radar.md`, `research-log.md`, `storage-angle.md` MongoDB Docker URL corrections.

## v0.5.0 - 2026-07-02

### Added
- Patch-based model output: `updates` array with `append`, `replace_section`, and `full` modes (legacy `files` still supported).
- Shared source collection across `auto` workflow tasks to avoid repeated collector fan-out.
- Prompt/output telemetry: `prompt_chars`, `output_chars`, `context_chars`, `shared_source_collection`.
- `convert_daily_paired_to_block()` for daily `### English` / `### 中文` migration.
- `docs/release-v0.5.0.md`.

### Changed
- CLI version bumped to `0.5.0`.
- OpenRouter two-stage runs omit raw `public_sources` from the main prompt after screening.
- Daily public-source budget lowered from 80 to 50 (screening pass covers filtering).
- `build_context` drops duplicate `automation/{task}.md` injection; task prompts remain the single instruction source.
- OpenRouter context files capped at 20k chars (`MAX_CONTEXT_FILE_CHARS`) except allowed output targets.
- `bilingualize` now converts daily paired reports to per-day block format.

### Fixed
- Token waste from full-file JSON rewrites on structure-preserved files (`research-log.md`, `radar.md`, etc.).

## v0.4.0 - 2026-07-02

### Added
- Block bilingual report format: weekly and monthly files use full `## English` then `## 中文` sections; daily files use `### English` then `### 中文` per day.
- `convert_paired_to_block()` and block-format detection helpers in `scripts/radar_bilingual.py`.
- Tests for block-format detection, substance counting, and paired-to-block conversion.
- `docs/release-v0.4.0.md`.

### Changed
- CLI version bumped to `0.4.0`.
- Templates, prompts, runner rules, automation cards, and architecture docs now describe block bilingual format instead of nested `中文：` / `English:` pairs.
- `weekly/2026-W27.md`, `weekly/2026-W28.md`, and `monthly/2026-07.md` converted to block format via `bilingualize`.
- Cloud agent commit step rebases onto `origin/main` before push to avoid schedule-run push rejections when `main` advances during long runs.

### Fixed
- Reading experience: users can read the full English report before scrolling to the full Chinese section.

## v0.3.1 - 2026-07-02

### Added
- Sequential reddit-rss collection with a 1s gap to reduce HTTP 429 bursts.
- `collapse_empty_chinese_label_url_pairs()` to fold empty `中文：` + `English: Label: URL` into single source lines.
- Validate warnings for empty `中文：` placeholder lines in reports.
- `redact_http_error_body()` to truncate provider API error bodies in logs.

### Changed
- Default `REDDIT_RSS_BATCH_SIZE` lowered from 3 to 1 in workflow vars and CLI defaults.
- Lobsters RSS is collected once via the dedicated `lobsters` lane (removed duplicate `SOCIAL_FEEDS` default).
- `.gitignore` now excludes `.env` and `.env.*`.

### Fixed
- Reddit subreddit RSS parallel bursts that triggered rate limits on shared runner IPs.

## v0.3.0 - 2026-07-02

### Added
- Proportional Chinese-substance validation: at least 60% of substantive English lines must have a real CJK Chinese counterpart (was a fixed floor of 3 lines, which let mostly-English reports pass `--require-chinese`).
- `---` separators between day sections in daily files for navigability.
- Tests for proportional bilingual coverage, URL-line exclusion, and identical-URL-pair collapsing.

### Changed
- Report format unified to nested bilingual pairs: each substantive field is a label bullet followed by `中文：` (first) and `English:` (second) sub-bullets; short metadata fields are single-line `中文值（English value）`; URLs, repo names, product names, and star counts are written once, never duplicated per language. Templates, runner prompt rules, prompts, automation cards, and docs all describe the same format.
- `daily/2026-07.md` and `weekly/2026-W27.md` converted to the nested format with all URLs and prose preserved; `monthly/2026-07.md` rewritten fully bilingual (previously 25 of 31 Chinese lines were empty).
- Pure-URL lines no longer count as substantive English lines in bilingual validation.
- `repair_identical_bilingual_pairs` collapses language-neutral identical pairs (URLs, repo names) into a single line, and still blanks copied English prose so the substance ratio check exposes it.
- Prompt-context truncation (`read_text`, `truncate_text`) now keeps both the head (titles, thesis) and the tail (recent entries) instead of dropping the file head.
- Secret scan excludes `automation/source-cache.jsonl` and `automation/collector-state.json` (machine-written external titles/URLs that can false-positive); reports and code stay fully scanned.
- Source collectors are indexed with `enumerate` instead of quadratic `list.index` lookups.
- CLI version bumped to `0.3.0`.

### Fixed
- `write_file` no longer reports `overwritten` for files it just created with `--force`.

## v0.2.6 - 2026-07-02

### Added
- `trigger` CLI command to start GitHub Actions via `repository_dispatch` (works when `workflow_dispatch` returns 403 for bot tokens).
- `repository_dispatch` listeners on `validate.yml` and `cloud-agent.yml`.

### Changed
- CLI version bumped to `0.2.6`.

## v0.2.5 - 2026-07-02

### Added
- `source-refresh` CLI command and `--collect-only` runner mode to refresh collectors without a model call.
- Fresh production telemetry for v0.2.2+ source lanes (Bluesky, Dev.to, PyPI RSS, reddit-rss).

### Changed
- CLI version bumped to `0.2.5`.
- `automation/source-lanes.md`, `source-health.md`, `collector-state.json`, and telemetry updated from a live collector refresh.

### Fixed
- Stale telemetry that still reflected pre-v0.2.2 Reddit JSON and zero-item PyPI lanes.

## v0.2.4 - 2026-07-02

### Added
- `validate --require-chinese` to require substantive CJK `中文` text in reports with enough English content.
- `workflow_dispatch` on `validate.yml` with optional date and strictness inputs.
- `docs/release-v0.2.4.md`.
- Tests for CJK substance checks and apply_updates Chinese guard.

### Changed
- CLI version bumped to `0.2.4`.
- `missing_chinese_substance` now checks for CJK characters, not merely non-empty `中文：` lines.
- Cloud agent validate uses `--strict-bilingual --require-chinese`.
- Push/PR validation enables `--require-chinese` by default.
- Seed daily/weekly/monthly executive summaries include real Simplified Chinese.

### Fixed
- Bilingual compliance that passed strict checks with empty Chinese placeholders.
- No manual path to trigger validation from GitHub Actions UI.

## v0.2.3 - 2026-07-02

### Added
- Bilingual duplicate detection and `repair_identical_bilingual_pairs()` to clear copied English from `中文：` lines.
- `validate --strict-bilingual` now errors when Chinese and English lines are identical.
- Warnings when Chinese sections are empty placeholders awaiting real translation.
- `rejected_repos` persistence in `automation/collector-state.json` for dead GitHub repos.
- `DISABLED_COLLECTORS` merges with JSON disabled collector list.
- `docs/release-v0.2.3.md`.

### Changed
- CLI version bumped to `0.2.3`.
- `bilingualize` repairs duplicate pairs instead of copying English into Chinese.
- `github_repo_exists()` returns false on 404 and records repo rejection; no longer treats network errors as exists.
- Release/tag collectors skip rejected repos.
- PR `validate.yml` runs `bilingualize` + strict validation for both seed date and current UTC date.
- `docs/cloud-agent.md` documents Reddit RSS default and collector disable precedence.

### Fixed
- Mechanical bilingual content that failed the spirit of bilingual reporting.
- Dead repo `KrisPowers/atlas-mcp` removed from active tracking and `sources.md`.
- English-label regex failed to capture text after `English: ` with a space.

## v0.2.2 - 2026-07-02

### Added
- `bilingualize` CLI command and `scripts/radar_bilingual.py` post-processing for daily/weekly/monthly reports.
- `validate --strict-bilingual` to treat missing `中文：` / `English:` markers as errors.
- `scripts/radar_collector_state.py` with `automation/collector-state.json` auto-disable after repeated collector failures.
- PyPI collector via RSS updates feed and per-package JSON metadata (`COLLECT_PYPI`, `PYPI_PACKAGES`).
- Reddit subreddit RSS daily rotation via `REDDIT_RSS_BATCH_SIZE`.
- Structure-preservation guards in `apply_updates` for headings and dated daily entries.
- `init --force` protection for substantial watchlist, radar, and research-log content.
- Tests for bilingual helpers, collector state, PyPI RSS, strict validation, and structure guards.
- Watchlist backfill replacing `Source required` placeholders with weak-evidence labels.

### Changed
- CLI version bumped to `0.2.2`.
- Cloud runner bilingualizes allowed report updates before writing files.
- Default Reddit subreddit list reduced; rotation spreads coverage across days.
- CI cloud-agent workflow runs `bilingualize` and `validate --strict-bilingual`.
- `docs/architecture.md` and `docs/cloud-agent.md` document collector auto-prune and PyPI RSS lane.

### Fixed
- PyPI collector returning zero items from JS-rendered HTML search pages.
- Duplicate bilingual warnings when `--strict-bilingual` is enabled.
- Stale watchlist `Source required` fields blocking maintenance signals.

## v0.2.1 - 2026-07-02

### Added
- `ensure` CLI command to create missing daily, weekly, and monthly report shells.
- Bilingual missing warnings in `validate`.
- Daily entry missing warnings in `validate`.
- `apply_updates` shrink guard to refuse suspiciously short full-file replacements.
- PyPI collector now parses the public PyPI search page instead of deprecated XML-RPC search.
- GitHub release repo discovery skips repositories that return HTTP 404.
- Calendar validation tests and `apply_updates` safety tests.
- CI now runs `ensure` + `validate` with the current UTC date.

### Changed
- `validate` no longer hard-fails on missing weekly or monthly files; those are warnings.
- Cloud runner ensures daily, weekly, and monthly shells before every task batch.
- Reddit collection is disabled by default (`COLLECT_REDDIT=false`).
- CLI version bumped to `0.2.1`.
- `docs/subscription-mode.md` now recommends `MAX_PUBLIC_SOURCE_ITEMS=80`.

### Fixed
- Cloud-agent validate self-lock that blocked commits on most calendar days.
- PR CI blind spot where only a fixed seed date was validated.
- PyPI collector returning zero items while reporting success.
- `apply_updates` comparing against truncated file tails from `read_text`.
- Invalid GitHub repos discovered from research logs causing release/tag collector noise.

## v0.2.0 - 2026-07-02

Cloud agent automation release.

Added:
- True GitHub Actions cloud-agent execution with OpenRouter mode.
- Low-cost model routing using DeepSeek V4 Flash, DeepSeek V4 Pro, and GLM 5.2.
- Free public source collection across HN, GitHub search, GitHub releases, GitHub tags, public changelog feeds, and arXiv RSS.
- Source-sweep candidate inbox to preserve broad coverage without polluting formal radar files.
- Automatic candidate promotion task with bounded promotion rules.
- Cost guards for prompt size, model call count, dry-run behavior, and OpenRouter fallback models.
- GitHub Actions release workflow for repository tags.

Changed:
- `source-sweep` is now discovery-only and can update only `research-log.md` and `sources.md`.
- Candidate promotion now happens through `promote-candidates`.
- Documentation now describes OpenRouter setup, cost controls, releases/tags/changelog collection, and candidate promotion.

Fixed:
- Prevented low-quality source-sweep candidates from being directly written into `agent-watchlist.md`, `radar.md`, or `storage-angle.md`.
- Added tests to lock promotion boundaries, budget behavior, and release/tag source tracking.

## v0.1.0 - 2026-07-02

Initial public release of Agent Radar.

Added:
- Markdown-first radar structure for daily, weekly, and monthly notes.
- Agent watchlist, user field notes, playbook, storage angle, sources, research log, and maintenance guide.
- Python standard-library CLI with `init`, `daily`, `weekly`, `monthly`, `status`, `validate`, and `brief`.
- Public-safe source discipline for public, logged-in, private, and inferred signals.
- First real daily update, weekly synthesis, and partial monthly review.
- GitHub Actions validation, obvious secret scan, and CLI unit tests.
