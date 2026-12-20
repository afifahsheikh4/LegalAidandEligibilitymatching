"""Legal Aid Eligibility and Case Matching System - console demo (Module 4)."""
from models import Applicant, LegalCase, CaseCategory
from eligibility import EligibilityRule, EligibilityChecker
from matcher import LawyerMatcher
from data_loader import load_lawyers

import utils.transport
import utils.session
ADMIN_PIN = "1234"  # demo only (FR-32: only authorized users do admin tasks)


def ask_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
        except ValueError:
            pass
        print("  Please enter a valid non-negative number.")


def applicant_flow():
    rule = EligibilityRule()
    checker = EligibilityChecker(rule)
    matcher = LawyerMatcher(load_lawyers())

    print("\n--- Applicant Details ---")
    name = input("Name: ")
    income = ask_number("Monthly income (Rs): ")
    applicant = Applicant(1, name, "", 1, income, "")

    cat = ""
    while cat not in ("civil", "criminal"):
        cat = input("Case type (civil/criminal): ").strip().lower()
    location = input("Your city: ").strip()
    desc = input("Describe your problem briefly: ")
    case = LegalCase(1, CaseCategory(cat), desc, location)

    # Feature 1: eligibility
    print(f"\nIncome threshold: Rs {rule.get_threshold():,.0f}")
    if not checker.check_eligibility(applicant.monthly_income):
        print("RESULT: NOT ELIGIBLE - your income is at or above the threshold. "
              "Matching stopped.")          # FR-22
        return
    print("RESULT: ELIGIBLE for legal aid.")

    # Feature 2: matching + ranking
    ranked = matcher.match(case)
    if not ranked:
        print(f"No available {cat} lawyer found in {location}. Please try later.")  # FR-28
        return
    print(f"\nRanked {cat} lawyers in {location} (low caseload > experience > low fees):")
    for i, l in enumerate(ranked, 1):
        print(f" {i}. {l}")


def admin_flow():
    if input("Admin PIN: ") != ADMIN_PIN:
        print("Access denied.")
        return
    rule = EligibilityRule()
    print(f"Current threshold: Rs {rule.get_threshold():,.0f}")
    new = ask_number("New threshold (Rs): ")
    rule.update_threshold(new)
    print(f"Threshold updated to Rs {new:,.0f} (rule #{rule.rule_id}).")


def main():
    while True:
        print("\n=== Legal Aid Eligibility & Case Matching ===")
        print("1. Apply for legal aid\n2. Admin: update income threshold\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            applicant_flow()
        elif choice == "2":
            admin_flow()
        elif choice == "3":
            break


if __name__ == "__main__":
    main()
