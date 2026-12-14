"""Feature 2: Lawyer Matching and Ranking (FR-24 to FR-28, NFR-08)."""


class LawyerMatcher:
    def __init__(self, lawyers):
        self.lawyers = lawyers

    def find_suitable_lawyers(self, case):
        """FR-24, FR-25: same case category, same location, available.
        Lawyers outside the chosen category are excluded (NFR-08)."""
        return [l for l in self.lawyers
                if l.specialization == case.category
                and l.location.lower() == case.location.lower()
                and l.available]

    def rank_lawyers(self, lawyers):
        """FR-26, FR-27: ranking rule
        1) lowest active caseload first (more time for the case)
        2) then most experience
        3) then lowest fees"""
        return sorted(lawyers, key=lambda l: (l.active_caseload, -l.experience_years, l.fees))

    def match(self, case):
        return self.rank_lawyers(self.find_suitable_lawyers(case))
