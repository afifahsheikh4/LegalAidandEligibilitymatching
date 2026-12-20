"""Flask API that exposes the Module 4 features to the React front end.
The business logic stays in eligibility.py and matcher.py; this file only
receives requests, calls that logic, and returns JSON."""
from flask import Flask, jsonify, request
from models import Applicant, LegalCase, CaseCategory
from eligibility import EligibilityRule, EligibilityChecker
from matcher import LawyerMatcher
from data_loader import load_lawyers
from lawyer_admin import set_lawyer_availability

app = Flask(__name__)
ADMIN_PIN = "1234"           # demo only (FR-32)
referrals = []               # in-memory referral requests (FR-09)


def lawyer_to_dict(l):
    return {"id": l.lawyer_id, "name": l.name, "email": l.email,
            "specialization": l.specialization.value, "location": l.location,
            "experienceYears": l.experience_years, "fees": l.fees,
            "activeCaseload": l.active_caseload, "available": l.available}


def rule_to_dict(r):
    return {"ruleId": r.rule_id, "threshold": r.income_threshold, "effectiveDate": r.effective_date}


@app.get("/api/rule")
def get_rule():
    return jsonify(rule_to_dict(EligibilityRule()))


@app.get("/api/cities")
def get_cities():
    return jsonify(sorted({l.location for l in load_lawyers()}))


@app.post("/api/check")
def check():
    """Feature 1 (eligibility) then Feature 2 (matching + ranking)."""
    d = request.get_json(force=True)
    try:
        income = float(d.get("income"))
        category = CaseCategory(d.get("category"))
    except (TypeError, ValueError):
        return jsonify({"error": "Please enter a valid income and case type."}), 400
    if income < 0 or not d.get("name", "").strip() or not d.get("city", "").strip():
        return jsonify({"error": "Name, city and a non-negative income are required."}), 400

    applicant = Applicant(1, d["name"].strip(), "", 1, income, "")
    case = LegalCase(1, category, d.get("description", ""), d["city"].strip())
    rule = EligibilityRule()
    eligible = EligibilityChecker(rule).check_eligibility(applicant.monthly_income)

    result = {"eligible": eligible, "income": income, "rule": rule_to_dict(rule),
              "category": category.value, "city": case.location, "lawyers": []}
    if eligible:                                    # FR-22: stop if not eligible
        ranked = LawyerMatcher(load_lawyers()).match(case)
        result["lawyers"] = [lawyer_to_dict(l) for l in ranked]
    return jsonify(result)


@app.post("/api/referral")
def referral():
    d = request.get_json(force=True)
    ref = {"referralId": len(referrals) + 1, "applicant": d.get("applicant"),
           "lawyerId": d.get("lawyerId"), "status": "Pending"}
    referrals.append(ref)
    return jsonify(ref)


def is_admin():
    return request.headers.get("X-Admin-Pin") == ADMIN_PIN


@app.post("/api/admin/login")
def admin_login():
    ok = (request.get_json(force=True) or {}).get("pin") == ADMIN_PIN
    return (jsonify({"ok": True}), 200) if ok else (jsonify({"error": "Wrong PIN"}), 401)


@app.get("/api/admin/lawyers")
def admin_lawyers():
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401
    return jsonify([lawyer_to_dict(l) for l in load_lawyers()])


@app.put("/api/admin/threshold")
def admin_threshold():
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401          # FR-32
    try:
        new = float(request.get_json(force=True).get("threshold"))
        rule = EligibilityRule()
        rule.update_threshold(new)                               # FR-23
    except (TypeError, ValueError):
        return jsonify({"error": "Threshold must be a positive number."}), 400
    return jsonify(rule_to_dict(rule))


@app.put("/api/admin/lawyers/<int:lawyer_id>/availability")
def admin_lawyer_availability(lawyer_id):
    """Feature 3: admin marks a lawyer as available or busy."""
    if not is_admin():
        return jsonify({"error": "Unauthorized"}), 401
    available = (request.get_json(force=True) or {}).get("available")
    try:
        row = set_lawyer_availability(lawyer_id, available)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    if row is None:
        return jsonify({"error": "Lawyer not found."}), 404
    lawyer = next(l for l in load_lawyers() if l.lawyer_id == lawyer_id)
    return jsonify(lawyer_to_dict(lawyer))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
