"""Feature 1: Eligibility Checking (FR-19 to FR-23, NFR-06, NFR-08)."""
import json
from datetime import date

CONFIG_PATH = "config.json"


class EligibilityRule:
    """Holds the income threshold. Stored in config.json so it can change
    without editing source code (NFR-06)."""

    def __init__(self, config_path=CONFIG_PATH):
        self.config_path = config_path
        with open(config_path) as f:
            cfg = json.load(f)
        self.rule_id = cfg["rule_id"]
        self.income_threshold = float(cfg["income_threshold"])
        self.effective_date = cfg["effective_date"]

    def get_threshold(self):
        return self.income_threshold

    def update_threshold(self, new_threshold):
        """FR-23: administrator updates threshold when policy changes."""
        if new_threshold <= 0:
            raise ValueError("Threshold must be positive.")
        self.income_threshold = float(new_threshold)
        self.rule_id += 1
        self.effective_date = date.today().isoformat()
        with open(self.config_path, "w") as f:
            json.dump({"rule_id": self.rule_id,
                       "income_threshold": self.income_threshold,
                       "effective_date": self.effective_date}, f, indent=2)


class EligibilityChecker:
    def __init__(self, rule):
        self.rule = rule

    def check_eligibility(self, income):
        """FR-19 to FR-21: below threshold -> eligible; at or above -> ineligible."""
        if income < 0:
            raise ValueError("Income cannot be negative.")
        return income < self.rule.get_threshold()
