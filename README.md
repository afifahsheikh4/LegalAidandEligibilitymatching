# LegalAid Match: Legal Aid Eligibility and Case Matching System

SE201 Semester Project, Module 4 prototype
Team Sleepers: Zara Amin (2025902), Afifah Sheikh (2025066)

A web app that checks whether an applicant qualifies for legal aid using an income threshold,
then matches eligible applicants with available lawyers ranked by caseload, experience and fees.

## Tech stack
| Layer | Technology |
|---|---|
| Front end | React 18 + Vite |
| Back end | Python 3 + Flask (REST API) |
| Data | JSON files (`config.json`, `data/lawyers.json`, 20 lawyers in 5 cities) |
| Testing | Python `unittest` (14 tests) |

## Features implemented
| Feature | Requirements | Classes (UML Iteration 4) |
|---|---|---|
| 1. Eligibility checking | FR-19 – FR-23, NFR-06, NFR-08 | `Applicant`, `EligibilityRule`, `EligibilityChecker` |
| 2. Lawyer matching and ranking | FR-24 – FR-28, NFR-08 | `LegalCase`, `Lawyer`, `LawyerMatcher` |
| Supporting: admin threshold update, referral request | FR-09, FR-23, FR-29, FR-32 | `Administrator` (PIN), `ReferralRequest` |

**Ranking rule:** lowest active caseload first, then most experience, then lowest fees.

## How to run
You need **Python 3.10+** and **Node.js 18+**. Use two terminals.

**Terminal 1: back end**
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Runs on http://127.0.0.1:5000

**Terminal 2: front end**
```bash
cd frontend
npm install
npm run dev
```
Then open **http://localhost:5173**.

**Run tests**
```bash
cd backend
python -m unittest discover -s tests -v
```

Admin demo PIN: `1234`

## Demo scenarios
| Scenario | Input | Expected |
|---|---|---|
| Eligible + matches | Rs 20,000 · Civil · Lahore | 3 ranked lawyers |
| Not eligible | Rs 90,000 · any | Stops with income vs threshold |
| No match | Rs 20,000 · Civil · Quetta | "No available lawyer" message |
| Policy change | Admin sets threshold to 100,000, then Rs 90,000 again | Now eligible |

## Project structure
```
backend/
  app.py            Flask API (connects React to the logic)
  models.py         User, Applicant, Lawyer, LegalCase, CaseCategory
  eligibility.py    Feature 1: EligibilityRule, EligibilityChecker
  matcher.py        Feature 2: LawyerMatcher
  data_loader.py    Loads lawyers from JSON
  config.json       Income threshold (editable without code changes)
  data/lawyers.json 20 sample lawyers
  main.py           Console version (optional)
  tests/            Unit and API tests
frontend/
  src/App.jsx       Screen switching and shared state
  src/api.js        All calls to the Flask API
  src/components/   Navbar, Home, ApplyForm, Results, LawyerCard, Admin, Footer
  src/styles.css    Palette: Justice Navy & Gold
```
