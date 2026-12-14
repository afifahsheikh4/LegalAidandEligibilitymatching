import json
from models import Lawyer, CaseCategory


def load_lawyers(path="data/lawyers.json"):
    with open(path) as f:
        rows = json.load(f)
    return [Lawyer(r["user_id"], r["name"], r["email"], r["lawyer_id"],
                   CaseCategory(r["specialization"]), r["location"],
                   r["experience_years"], r["fees"], r["active_caseload"], r["available"])
            for r in rows]
