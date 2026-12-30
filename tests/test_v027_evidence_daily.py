import datetime as dt
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import cloud_agent_runner as runner  # noqa: E402

DAY = dt.date(2026, 12, 30)
PAGE = "The agent deleted nothing: every one of 30 runs was a dry run. The vendor resumed the rollout on Monday. " * 20
FACTS = {"relevant": True, "facts": [
    {"claim": "All 30 runs were dry runs.", "quote": "every one of 30 runs was a dry run", "kind": "scope"},
    {"claim": "The rollout resumed.", "quote": "The vendor resumed the rollout on Monday", "kind": "status"}]}
ZH = "这家厂商确认全部三十次测试运行都只是试运行，没有任何资源被真正删除。"
DRAFT = {
    "lead": [{"en": "All 30 runs were dry runs.", "zh": ZH, "facts": ["F1"]}],
    "items": [{"title_en": "Nothing was deleted", "title_zh": "没有资源被删除", "body": [
        {"en": "All 30 runs were dry runs.", "zh": ZH, "facts": ["F1"]},
        {"en": "The roll\u2011out has resumed. (F1, F2)", "zh": ZH, "facts": ["F2"]},
        {"en": "It cost $900.", "zh": "费用为 900 美元。", "facts": ["F1"]}],
        "takeaway": {"en": "Check the dry-run flag.", "zh": ZH, "facts": ["F1"]}}],
    "briefs": [],
}


class EvidenceDailyRunTest(unittest.TestCase):
    def run_daily(self, root: Path, replies: list) -> dict | None:
        (root / "automation/screening").mkdir(parents=True)
        (root / "daily").mkdir()
        (root / f"automation/screening/{DAY}.json").write_text(json.dumps({"candidates": [
            {"id": "scr-1", "title": "T", "evidence": ["https://a.example/1"], "signal_class": "mainstream_product"}]}))
        page = {"status": "read", "text": PAGE, "published": "", "linked": "", "detail": ""}
        answers = [{"choices": [{"message": {"content": json.dumps(r)}}]} for r in replies]
        runner.RUN_AUDIT.update(apply_warnings=[], ai_gateway_calls=0)
        with mock.patch.object(runner.radar_evidence, "read_source", return_value=page), \
                mock.patch.object(runner, "call_ai_gateway_model", side_effect=answers):
            return runner.run_evidence_daily(root, DAY)

    def test_block_is_published_with_its_own_chinese(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = self.run_daily(root, [FACTS, DRAFT])
            path = root / "daily/2026-12.md"
            path.write_text("# Daily\n\n## 2026-12-29\n\n### English\n\n- old entry kept as it was\n\n### 中文\n\n- 旧条目保持原样不变\n")
            with mock.patch.object(runner, "request_chinese_mirror") as mirror:
                runner.apply_updates(root, ["daily/2026-12.md"], result, task="daily")
            text = path.read_text()
            mirror.assert_not_called()
        self.assertIn("old entry kept as it was", text)
        self.assertIn("#### 1. Nothing was deleted", text)
        self.assertIn("The roll-out has resumed.", text)
        self.assertNotIn("(F", text)
        self.assertNotIn("$900", text)
        self.assertEqual(runner.RUN_AUDIT["evidence_dropped"], 1)

    def test_nothing_supported_falls_back_to_title_synthesis(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(self.run_daily(Path(tmp), [{"facts": [], "relevant": False}]))
        self.assertIn("used title synthesis", runner.RUN_AUDIT["apply_warnings"][-1])

    def test_switch_restores_title_synthesis(self):
        with mock.patch.dict(os.environ, {"AGENT_RADAR_MODEL_PROVIDER": "vercel-ai-gateway", "EVIDENCE_DAILY": "false"}):
            self.assertFalse(runner.evidence_daily_enabled())


class PipelineFixesTest(unittest.TestCase):
    def test_rejected_effort_is_retried_without_it(self):
        sent = []

        def urlopen(request, timeout=0):
            sent.append(json.loads(request.data))
            if "reasoning" in sent[-1]:
                raise urllib.error.HTTPError(request.full_url, 400, "bad", {}, io.BytesIO(b"{}"))
            return io.BytesIO(json.dumps({"choices": [{"message": {"content": "{}"}}]}).encode())

        with mock.patch.object(runner.urllib.request, "urlopen", urlopen), mock.patch.object(runner.time, "sleep"), \
                mock.patch.dict(os.environ, {"AI_GATEWAY_API_KEY": "k"}):
            runner.call_ai_gateway_model("p", "m", role="synthesis", effort="low")
        self.assertEqual([m["model"] for m in sent], ["m", "m"])

    def test_colliding_model_ids_become_distinct(self):
        data = {"candidates": [{"id": "scr-1", "title": t, "evidence": [f"https://{t}.example"]} for t in "ab"]}
        ids = [c["id"] for c in runner.enrich_screening_with_ids(data)["candidates"]]
        self.assertEqual(ids[0], "scr-1")
        self.assertEqual(len(set(ids)), 2)

    def test_gap_line_does_not_hide_a_covered_direction(self):
        gap = "- Missing mainstream_product: no OpenAI changelog."
        self.assertTrue(runner.content_has_mainstream_signal("- OpenAI shipped hooks.\n" + gap))
        self.assertFalse(runner.content_has_mainstream_signal(gap))

    def test_bullet_ends_at_heading(self):
        text = "- Signal: a\n  - Source: x\n\n#### 3. Next\n\n- Tool: b\n"
        self.assertEqual(runner.split_daily_signal_bullets(text), ["- Signal: a\n  - Source: x", "- Tool: b"])

    def test_published_line_carries_no_prompt_marker(self):
        line = runner.shorten_line("word " * 100, 120)
        self.assertLessEqual(len(line), 120)
        self.assertNotIn("truncated", line)

    def test_hn_link_story_keeps_its_own_thread(self):
        items: list = []
        hit = {"objectID": "7", "url": "https://a.example/x", "title": "Agents", "points": 20}
        with mock.patch.object(runner, "request_json", return_value={"hits": [hit]}):
            runner.collect_hn_items("agents", 1, items, set())
        self.assertIn("thread=https://news.ycombinator.com/item?id=7", items[0]["note"])


if __name__ == "__main__":
    unittest.main()
