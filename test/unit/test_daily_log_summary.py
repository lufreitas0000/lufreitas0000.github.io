"""Daily-log cards show concise, escaped summary text; other cards do not."""
from pathlib import Path
import unittest

from bs4 import BeautifulSoup
from web_engine.infra.feed_renderer import render_feed_controls_and_cards
from web_engine.services.pipeline import filter_and_sort_feed_nodes
from test.unit.test_daily_log_and_embargo import _make_daily_node


class TestDailyLogSummary(unittest.TestCase):
    def test_daily_cards_show_safe_summary_only(self) -> None:
        template = Path(__file__).resolve().parents[2] / "site/templates/feed_controls.html"
        daily = _make_daily_node(summary="A result <script>not executable</script> & evidence.")
        other = _make_daily_node(node_id="other", kind="note", summary="Not inline")
        soup = BeautifulSoup(render_feed_controls_and_cards((daily, other), template), "html.parser")
        cards = soup.select(".feed-card")
        self.assertEqual(cards[0].select_one(".daily-log-summary").get_text(), daily.summary)
        self.assertIsNone(cards[0].select_one("script"))
        self.assertIsNone(cards[1].select_one(".daily-log-summary"))
        self.assertIsNotNone(cards[0].select_one(".feed-card-title a"))

    def test_daily_dates_precede_manual_order(self) -> None:
        old = _make_daily_node(node_id="old", event_date="2026-11-01", order=1)
        new = _make_daily_node(node_id="new", event_date="2026-11-02", order=999)
        nodes = filter_and_sort_feed_nodes((old, new), allow_embargoed_preview=True)
        self.assertEqual([node.node_id for node in nodes], ["new", "old"])

    def test_feed_sorts_chronological_posts_newest_first_before_concepts(self) -> None:
        proj = _make_daily_node(node_id="proj", kind="project", date="2026-11-13", event_date="", order=10)
        note = _make_daily_node(node_id="note-dec", kind="note", date="2026-12-08", event_date="", order=90)
        daily = _make_daily_node(node_id="log-dec", kind="daily-log", date="2026-12-04", event_date="2026-12-04", order=100)
        concept = _make_daily_node(node_id="concept-a", kind="concept", date="2026-12-09", event_date="", order=5)
        ordered = filter_and_sort_feed_nodes((proj, concept, daily, note), allow_embargoed_preview=True)
        self.assertEqual([n.node_id for n in ordered], ["note-dec", "log-dec", "proj", "concept-a"])

    def test_inline_backticks_render_as_code_outside_math(self) -> None:
        from web_engine.infra.math_markdown import format_escaped_tex, format_inline_tex_and_amp

        cap = format_inline_tex_and_amp("Showing `JFNK` and $\\Delta E < 10^{-3}$ for `5,250` runs.")
        self.assertIn("<code>JFNK</code>", cap)
        self.assertIn("<code>5,250</code>", cap)
        self.assertNotIn("`", cap)
        self.assertIn(r"\(\Delta E &lt; 10^{-3}\)", cap)

        toc = format_escaped_tex("Scorecard (`5,250` runs) for $H_K$")
        self.assertIn("<code>5,250</code>", toc)
        self.assertNotIn("`", toc)
        self.assertIn(r"\(H_K\)", toc)
