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
