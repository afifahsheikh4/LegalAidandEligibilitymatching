"""Domain classes - names match the Module 3 UML class diagram (Iteration 4)."""
from enum import Enum


class CaseCategory(Enum):
    CIVIL = "civil"
    CRIMINAL = "criminal"


class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email


class Applicant(User):
    def __init__(self, user_id, name, email, applicant_id, monthly_income, contact_number):
        super().__init__(user_id, name, email)
        self.applicant_id = applicant_id
        self.monthly_income = monthly_income
        self.contact_number = contact_number


class LegalCase:
    def __init__(self, case_id, category, description, location):
        self.case_id = case_id
        self.category = category          # CaseCategory
        self.description = description
        self.location = location
        self.case_status = "Submitted"


class Lawyer(User):
    def __init__(self, user_id, name, email, lawyer_id, specialization, location,
                 experience_years, fees, active_caseload, available):
        super().__init__(user_id, name, email)
        self.lawyer_id = lawyer_id
        self.specialization = specialization  # CaseCategory
        self.location = location
        self.experience_years = experience_years
        self.fees = fees
        self.active_caseload = active_caseload
        self.available = available

    def __str__(self):
        return (f"{self.name:<18} | {self.specialization.value:<8} | {self.location:<10} | "
                f"{self.experience_years:>2} yrs | Rs {self.fees:>6} | caseload {self.active_caseload}")
