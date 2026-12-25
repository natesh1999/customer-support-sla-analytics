import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import analysis


class PipelineTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = analysis.load_and_validate(ROOT / "tickets.csv")
        cls.con = analysis.build_database(cls.df)
        cls.results = analysis.run_queries(cls.con)

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def test_star_schema_keeps_every_ticket(self):
        count = self.con.execute("SELECT COUNT(*) FROM ticket_view").fetchone()[0]
        self.assertEqual(count, len(self.df))

    def test_running_total_matches_rows(self):
        self.assertEqual(self.results["monthly_trend"].running_total.iloc[-1], len(self.df))

    def test_backlog_matches_data(self):
        self.assertEqual(self.results["team_scorecard"].backlog.sum(), (self.df.status != "Resolved").sum())


if __name__ == "__main__":
    unittest.main()
