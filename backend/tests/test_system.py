"""Test cases from Module 2 section 3.4 (Verification check)."""
import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import LegalCase, CaseCategory
from eligibility import EligibilityRule, EligibilityChecker
from matcher import LawyerMatcher
from data_loader import load_lawyers


class TestEligibility(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.cfg = os.path.join(self.tmp, "config.json")
        with open(self.cfg, "w") as f:
            json.dump({"rule_id": 1, "income_threshold": 50000, "effective_date": "2026-12-01"}, f)
        self.checker = EligibilityChecker(EligibilityRule(self.cfg))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_income_below_threshold_is_eligible(self):        # FR-20
        self.assertTrue(self.checker.check_eligibility(30000))

    def test_income_equal_threshold_is_ineligible(self):      # FR-21 boundary
        self.assertFalse(self.checker.check_eligibility(50000))

    def test_income_above_threshold_is_ineligible(self):      # FR-21
        self.assertFalse(self.checker.check_eligibility(80000))

    def test_negative_income_rejected(self):
        with self.assertRaises(ValueError):
            self.checker.check_eligibility(-1)

    def test_admin_threshold_change_rechecks(self):           # FR-23, NFR-06
        rule = EligibilityRule(self.cfg)
        rule.update_threshold(70000)
        checker = EligibilityChecker(EligibilityRule(self.cfg))  # reload from file
        self.assertTrue(checker.check_eligibility(60000))


class TestMatching(unittest.TestCase):
    def setUp(self):
        self.matcher = LawyerMatcher(load_lawyers())

    def test_civil_case_only_civil_lawyers(self):              # FR-24, NFR-08
        result = self.matcher.match(LegalCase(1, CaseCategory.CIVIL, "", "Lahore"))
        self.assertTrue(result)
        self.assertTrue(all(l.specialization == CaseCategory.CIVIL for l in result))

    def test_criminal_case_only_criminal_lawyers(self):
        result = self.matcher.match(LegalCase(2, CaseCategory.CRIMINAL, "", "Islamabad"))
        self.assertEqual([l.name for l in result], ["Hira Shah", "Asad Mehmood"])

    def test_unavailable_lawyers_excluded(self):               # FR-25
        result = self.matcher.match(LegalCase(3, CaseCategory.CRIMINAL, "", "Islamabad"))
        self.assertNotIn("Faisal Raza", [l.name for l in result])

    def test_no_match_returns_empty(self):                     # FR-28
        result = self.matcher.match(LegalCase(4, CaseCategory.CIVIL, "", "Quetta"))
        self.assertEqual(result, [])

    def test_ranking_order(self):                              # FR-26, FR-27
        result = self.matcher.match(LegalCase(5, CaseCategory.CIVIL, "", "Lahore"))
        # caseload 1 tie -> Sana (9 yrs) beats Bilal (5 yrs); Ayesha (caseload 3) last
        self.assertEqual([l.name for l in result], ["Sana Malik", "Bilal Ahmed", "Ayesha Khan"])


    def test_dataset_has_20_lawyers(self):
        self.assertEqual(len(self.matcher.lawyers), 20)


class TestApi(unittest.TestCase):
    def setUp(self):
        from app import app
        self.client = app.test_client()

    def test_api_eligible_returns_ranked_lawyers(self):
        r = self.client.post("/api/check", json={"name": "A", "income": 20000,
                                                  "category": "civil", "city": "Karachi"})
        d = r.get_json()
        self.assertTrue(d["eligible"])
        self.assertEqual([l["name"] for l in d["lawyers"]], ["Danish Memon", "Rabia Siddiqui"])

    def test_api_ineligible_returns_no_lawyers(self):
        d = self.client.post("/api/check", json={"name": "A", "income": 90000,
                                                  "category": "civil", "city": "Lahore"}).get_json()
        self.assertFalse(d["eligible"])
        self.assertEqual(d["lawyers"], [])

    def test_api_admin_requires_pin(self):
        r = self.client.put("/api/admin/threshold", json={"threshold": 1})
        self.assertEqual(r.status_code, 401)


class TestLawyerAvailability(unittest.TestCase):                # Feature 3
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.path = os.path.join(self.tmp, "lawyers.json")
        shutil.copy("data/lawyers.json", self.path)            # never touch the real file

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_marking_busy_removes_lawyer_from_matches(self):
        from lawyer_admin import set_lawyer_availability
        sana = next(l for l in load_lawyers(self.path) if l.name == "Sana Malik")
        set_lawyer_availability(sana.lawyer_id, False, self.path)
        result = LawyerMatcher(load_lawyers(self.path)).match(LegalCase(6, CaseCategory.CIVIL, "", "Lahore"))
        self.assertEqual([l.name for l in result], ["Bilal Ahmed", "Ayesha Khan"])

    def test_marking_available_adds_lawyer_back(self):
        from lawyer_admin import set_lawyer_availability
        faisal = next(l for l in load_lawyers(self.path) if l.name == "Faisal Raza")
        set_lawyer_availability(faisal.lawyer_id, True, self.path)
        result = LawyerMatcher(load_lawyers(self.path)).match(LegalCase(7, CaseCategory.CRIMINAL, "", "Islamabad"))
        self.assertIn("Faisal Raza", [l.name for l in result])

    def test_unknown_lawyer_returns_none(self):
        from lawyer_admin import set_lawyer_availability
        self.assertIsNone(set_lawyer_availability(999, False, self.path))

    def test_api_availability_requires_pin(self):
        from app import app
        r = app.test_client().put("/api/admin/lawyers/1/availability", json={"available": False})
        self.assertEqual(r.status_code, 401)


if __name__ == "__main__":
    unittest.main(verbosity=2)
