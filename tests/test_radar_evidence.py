import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import radar_evidence as ev  # noqa: E402

SOURCE = "Every delete used DryRun=True, so nothing was removed.\nIn 30 test runs it targeted a production volume 6 times."


def cand(url, **extra):
    return {"id": "scr-1a2b3c4d", "title": "T", "evidence": [url], "signal_class": "mainstream_product",
            "relevance_score": 5, **extra}


class SelectionTest(unittest.TestCase):
    def test_colliding_model_ids_do_not_drop_candidates(self):
        fresh, _ = ev.select_candidates([cand("https://a.example/1"), cand("https://b.example/2")], {})
        self.assertEqual(len({row["id"] for row in fresh}), 2)

    def test_same_url_and_covered_url_are_not_read_again(self):
        fresh, repeats = ev.select_candidates(
            [cand("https://a.example/1"), cand("https://A.example/1/"), cand("https://b.example/2")],
            {"https://b.example/2": "2026-12-01"})
        self.assertEqual([row["url"] for row in fresh], ["https://a.example/1"])
        self.assertEqual(repeats[0]["covered"], "2026-12-01")

    def test_sweep_only_url_does_not_count_as_covered(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "daily").mkdir()
            (Path(tmp) / "daily" / "2026-12.md").write_text(
                "## 2026-12-28\n### English\n\n#### 2. New Signals\n- https://a.example/1\n\n"
                "#### 7. Radar Sweep\n- https://b.example/2\n\n#### 8. Assessment & Gaps\n- x\n", encoding="utf-8")
            self.assertEqual(list(ev.covered_urls(Path(tmp), dt.date(2026, 12, 29))), ["https://a.example/1"])


class ReadingTest(unittest.TestCase):
    def test_private_addresses_are_refused(self):
        for url in ("http://127.0.0.1/x", "http://169.254.169.254/latest", "http://10.0.0.1/", "file:///etc/passwd"):
            self.assertFalse(ev.is_public_url(url), url)

    def test_clip_never_inserts_a_marker(self):
        text = "First sentence. " * 100
        self.assertTrue(text.startswith(ev.clip(text, 200)))

    def test_failed_fetch_is_unread(self):
        with mock.patch.object(ev, "http_get", side_effect=OSError("HTTP Error 403")):
            self.assertEqual(ev.read_source("https://a.example/1")["status"], "unread")

    def test_hn_title_comes_from_the_thread(self):
        thread = '{"title": "Doomerism is more exhausting than AI", "text": "%s", "children": []}' % ("x " * 300)
        with mock.patch.object(ev, "http_get", return_value=thread):
            row = ev.read_source("https://news.ycombinator.com/item?id=51089986")
        self.assertEqual(row["title"], "Doomerism is more exhausting than AI")

    def test_post_reads_the_article_it_links_to(self):
        article = "<article>" + "<p>Real cause of the incident.</p>" * 40 + "</article>"
        with mock.patch.object(ev, "http_get", return_value=article):
            text = ev.with_linked_article({"text": "look at this", "linked": "https://a.example/1"})
        self.assertIn("Real cause", text)
        self.assertIn("look at this", text)


class GroundingTest(unittest.TestCase):
    def test_invented_quote_and_number_are_dropped(self):
        kept, dropped = ev.check_facts({"facts": [
            {"claim": "Deletes were dry runs.", "quote": "every delete used DryRun=True"},
            {"claim": "It needed manual remediation.", "quote": "required manual remediation"},
            {"claim": "It hit prod 9 times.", "quote": "targeted a production volume 6 times"},
        ]}, SOURCE)
        self.assertEqual([fact["claim"] for fact in kept], ["Deletes were dry runs."])
        self.assertEqual(len(dropped), 2)

    def test_sentence_needs_known_facts_numbers_and_both_languages(self):
        facts = {"F1": {"claim": "6 of 30 runs", "quote": "30 test runs 6 times"}}
        good = {"en": "6 of 30 runs.", "zh": "30 次中有 6 次。", "facts": ["F1"]}
        kept, dropped = ev.check_sentences([
            good, {"en": "No source.", "zh": "无来源。", "facts": []}, {**good, "facts": ["F1", "F9"]},
            {**good, "zh": "30 次中有 7 次。"}, {**good, "zh": ""}], facts)
        self.assertEqual(kept, [good])
        self.assertEqual(len(dropped), 4)

    def test_names_with_digits_and_words_for_numbers(self):
        self.assertEqual(ev.numbers("E2B and Kimi K3 v2.1.312, 5,000 users"), {"2.1.312", "5000"})
        self.assertLessEqual({"12", "6"}, ev.supported_numbers("In December the bill fell from six dollars"))

    def test_scales_agree_across_languages(self):
        self.assertEqual(ev.numbers("1.76 million"), ev.numbers("176 万"))
        self.assertEqual(ev.numbers("1.76M tokens in 42.7ms"), {"1760000", "42.7"})
        self.assertIn("2000000", ev.supported_numbers("92% of the two million tokens"))
        self.assertNotEqual(ev.numbers("2 million"), ev.numbers("2 亿"))

    def test_render_drops_item_left_without_support(self):
        evidence = {"sources": [{"id": "s", "url": "https://a.example/1", "depth": "full", "facts": [
            {"id": "F1", "claim": "c", "quote": "q"}]}]}
        row = {"en": "A.", "zh": "甲。", "facts": ["F1"]}
        draft = {"lead": [row], "items": [
            {"title_en": "Kept", "title_zh": "保留", "body": [row, row], "takeaway": None},
            {"title_en": "Gone", "title_zh": "删除", "body": [row, {**row, "facts": ["F7"]}]}]}
        text, _ = ev.render("2026-12-29", draft, evidence, {"listed": []})
        evidence["sources"][0]["depth"] = "brief"
        short, dropped = ev.render("2026-12-29", {**draft, "briefs": [row]}, evidence, {"listed": []})
        self.assertNotIn("Kept", short)
        self.assertIn("In brief", short)
        self.assertIn("item rests on one short post: Kept", dropped)
        self.assertIn("Kept", text)
        self.assertNotIn("Gone", text)


if __name__ == "__main__":
    unittest.main()
