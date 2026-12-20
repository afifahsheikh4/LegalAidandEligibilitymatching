# ⚖️ LegalAid Match
### Legal Aid Eligibility & Case Matching System

**SE201 – Software Engineering Semester Project | Module 4 Prototype**

**Team Sleepers**
- Zara Amin (2025902)
- Afifah Sheikh (2025102)

---

## 📌 Project Overview

LegalAid Match is a web-based system designed to simplify the legal aid application and lawyer-matching process.

The system checks whether an applicant qualifies for legal aid based on their monthly income and a configurable income threshold. Applicants who meet the eligibility criteria can be matched with available lawyers based on their case category and city.

Lawyers are ranked using three factors:
1. Lowest active caseload.
2. Highest professional experience.
3. Lowest consultation fees.

The system also includes an administrator panel where the admin can update the income eligibility threshold and manage lawyer availability.

The main goal is to make legal aid allocation more organized, transparent, and accessible.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite |
| Backend | Python 3, Flask (REST API) |
| Data Storage | JSON files |
| Testing | Python unittest, pytest |
| API Communication | REST API |

---

## ✨ Key Features

### 1. Legal Aid Eligibility Checking
**Requirements:** FR-19 to FR-23, NFR-06, NFR-08

- Applicants enter their monthly income and case details.
- The system compares their income against the current eligibility threshold.
- Applicants with income below the threshold are considered eligible.
- Applicants whose income is equal to or greater than the threshold are not eligible.

**Modules:** `Applicant`, `EligibilityRule`, `EligibilityChecker`

### 2. Lawyer Matching and Ranking
**Requirements:** FR-24 to FR-28, NFR-08

- Matches eligible applicants with lawyers based on city and case category.
- Excludes lawyers who are currently marked as busy.
- Ranks available lawyers using:
  1. Lowest active caseload.
  2. Highest experience.
  3. Lowest fees.

**Modules:** `LegalCase`, `Lawyer`, `LawyerMatcher`

### 3. Lawyer Availability Management
**Requirements:** FR-25, FR-32

- Administrators can mark lawyers as available or busy.
- Availability changes are saved directly to `data/lawyers.json`.
- Updated availability is immediately reflected in subsequent matching requests.
- Busy lawyers are automatically excluded from search results.

**Module:** `Administrator.manageLawyers` (`lawyer_admin.py`)

### 4. Additional Features

- Admin authentication using a PIN.
- Configurable income eligibility threshold.
- Referral request submission.
- Persistent storage of lawyer availability and system configuration.

---

## ⚙️ Eligibility and Matching Rules

### Eligibility Rule

The system uses the following condition:

| Monthly Income | Result |
|---|---|
| Below the threshold | Eligible |
| Equal to the threshold | Not Eligible |
| Above the threshold | Not Eligible |

The income threshold can be changed through the administrator panel without modifying the source code.

### Lawyer Ranking Rule

Available lawyers are ranked in the following priority order:

1. Lowest active caseload (ascending).
2. Highest years of experience (descending).
3. Lowest consultation fees (ascending).

This ensures that lawyers with fewer active cases are prioritized, followed by more experienced and affordable lawyers.

---

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or above
- Node.js 18 or above
- npm

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Start the Backend

Open the first terminal:

```bash
cd backend
python -m pip install -r requirements.txt
python app.py
```

The Flask backend will run at:

`http://127.0.0.1:5000`

### 3. Start the Frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at:

`http://localhost:5173`

Open this address in your browser to use the application.

**Note:** Both the frontend and backend terminals must remain running while using the application. Vite automatically forwards `/api` requests to the Flask backend.

---

## 🔐 Administrator Access

The project includes an administrator panel for managing system settings and lawyer availability.

**Demo Admin PIN:**

```text
1234
```

Administrators can:

- View the complete lawyer list.
- Update the income eligibility threshold.
- Change lawyer availability between Available and Busy.

Admin API requests require the PIN to be sent through the `X-Admin-Pin` HTTP header.

Requests with an incorrect or missing PIN return:

`401 Unauthorized`

---

## 🔗 API Endpoints

### Public Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/rule` | Retrieve the current income threshold |
| GET | `/api/cities` | Get cities with registered lawyers |
| POST | `/api/check` | Check eligibility and retrieve ranked lawyers |
| POST | `/api/referral` | Submit a referral request |

### Admin Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/admin/login` | Verify administrator PIN |
| GET | `/api/admin/lawyers` | Retrieve all lawyers |
| PUT | `/api/admin/threshold` | Update income eligibility threshold |
| PUT | `/api/admin/lawyers/<id>/availability` | Update lawyer availability |

**Authentication:** Admin endpoints require the `X-Admin-Pin` header, except for the login endpoint.

---

## 🧪 Running Tests

The backend includes **18 automated tests** covering eligibility checking, lawyer matching, API responses, and availability management.

To run the tests using Python's built-in unittest framework:

```bash
cd backend
python -m unittest discover -s tests -v
```

Alternatively, if pytest is installed:

```bash
python -m pytest
```

### Test Coverage

| Test Group | Number of Tests | Coverage |
|---|---:|---|
| TestEligibility | 5 | Income validation, threshold comparison and updates |
| TestMatching | 6 | Category filtering, availability, ranking and matching |
| TestApi | 3 | Eligibility API responses and admin authentication |
| TestLawyerAvailability | 4 | Availability updates, unknown IDs and PIN validation |
| **Total** | **18** | |

---

## 🎯 Demo Scenarios

The following scenarios can be used to demonstrate the system's functionality.

| Scenario | Input / Action | Expected Result |
|---|---|---|
| Eligible Applicant | Rs. 20,000, Civil, Lahore | Three ranked lawyers: Sana Malik, Bilal Ahmed and Ayesha Khan |
| Ineligible Applicant | Rs. 90,000 | Application rejected based on the income threshold |
| No Available Match | Rs. 20,000, Civil, Quetta | Displays "No available lawyer" |
| Income Threshold Update | Admin changes threshold to Rs. 100,000, then applicant enters Rs. 90,000 | Applicant becomes eligible |
| Lawyer Availability Update | Admin marks Sana Malik as Busy, then repeats the Lahore search | Two lawyers are displayed; Sana Malik is excluded |

---

## 📁 Project Structure

```text
LegalAid-Match/
│
├── backend/
│   ├── app.py                 # Flask REST API
│   ├── models.py              # Application data models
│   ├── eligibility.py         # Eligibility checking logic
│   ├── matcher.py             # Lawyer matching and ranking
│   ├── lawyer_admin.py        # Lawyer availability management
│   ├── data_loader.py         # Loads lawyer data from JSON
│   ├── config.json            # Configurable income threshold
│   ├── data/
│   │   └── lawyers.json       # Sample dataset of 20 lawyers
│   ├── main.py                # Optional console application
│   ├── requirements.txt
│   └── tests/
│       ├── TestEligibility
│       ├── TestMatching
│       ├── TestApi
│       └── TestLawyerAvailability
│
└── frontend/
    ├── src/
    │   ├── App.jsx            # Main application and shared state
    │   ├── api.js             # Backend API communication
    │   ├── components/
    │   │   ├── Navbar
    │   │   ├── Home
    │   │   ├── ApplyForm
    │   │   ├── Results
    │   │   ├── LawyerCard
    │   │   ├── Admin
    │   │   └── Footer
    │   └── styles.css         # Application styling
    │
    └── package.json
```

---

## 🎨 User Interface

The frontend is built using React and follows a **Justice Navy & Gold** color palette to create a clean, professional interface suitable for a legal aid platform.

The application includes:
- Home page
- Legal aid application form
- Eligibility results and lawyer recommendations
- Lawyer information cards
- Administrator dashboard
- Footer and navigation components

---

## ⚠️ Important Notes

- The project uses JSON files for data storage.
- Administrator actions modify `config.json` and `data/lawyers.json`.
- Changes are persisted and reflected in subsequent application requests.
- The admin PIN is intended for prototype demonstration and is not a production-grade authentication mechanism.

**Resetting Demo Data**

After demonstrating administrator features, restore the original configuration and lawyer dataset using:

```bash
git restore backend/config.json backend/data/lawyers.json
```

This prevents demonstration changes from being included in future commits.

---

## 📚 Project Information

| Detail | Description |
|---|---|
| Project | LegalAid Match |
| Course | SE201 – Software Engineering |
| Module | Module 4 |
| Prototype | Iteration 4 |
| Team | Team Sleepers |
| Frontend | React 18 + Vite |
| Backend | Python + Flask |
| Testing | 18 Automated Tests |

---

**LegalAid Match – Making Legal Aid More Accessible Through Technology.**
