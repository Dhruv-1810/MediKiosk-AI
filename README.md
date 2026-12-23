<div align="center">

# 🏥 MediKiosk AI

**Organised patient history, AI-drafted summaries, doctor-verified records.**

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini_API-4285F4?logo=googlegemini&logoColor=white)

[Repository](https://github.com/Dhruv-1810/MediKiosk-AI) · [Setup](#-run-it-locally) · [Architecture](#-architecture) · [Roadmap](#-roadmap)

</div>

---

## 📌 The Problem

Consultation time in busy outpatient departments is very limited, while a patient's history is often scattered across memory, paper prescriptions and reports. Doctors may have to reconstruct it during the visit, which risks repeated questions and missed details.

*Hackathon problem statement: Patient Case-Taking Software.*

## 💡 Our Solution

MediKiosk AI is a staff-facing web application that keeps a patient's history, visits and reports in one record. Google Gemini turns the recorded history and visits into a **draft** summary that also lists missing and unclear information. A doctor edits and verifies it.

**What sets the design apart**

- **Human in the loop:** every AI summary starts as a draft, and verification requires a doctor's explicit confirmation.
- **Gaps are surfaced:** the model is asked to report what is missing or unclear, and told not to invent facts.
- **Limited identifiers:** the prompt sends age and gender, not name, phone, address or Patient ID. Free-text fields are sent as written.
- **Traceability:** summaries record who generated, last edited and verified them.

---

## ✨ Features

| Area | What works today |
|---|---|
| **Patients** | Registration (nurse/admin), auto-generated ID (`MED-YYYY-XXXXXXXX`), printable ID card |
| **Medical history** | Past history, medications, allergies, family and personal history, notes |
| **Visits** | Chief complaint, symptoms, clinical notes, recorded-by and date |
| **Documents** | PDF upload with extension, 10 MB size and file-signature checks; optional visit link; view and delete |
| **AI summary** | Doctor-triggered summary with important findings, missing and unclear information |
| **Review** | Doctor edits drafts, then verifies; verified summaries are locked in the review screen |
| **Dashboard** | Patient, draft, verified and report counts; search by ID, name or phone; filter by summary status |
| **Access control** | Login plus role checks for Nurse, Doctor and Admin |

---

## 🤖 AI Integration

| | |
|---|---|
| **Model** | `gemini-3.5-flash-lite` via the `google-genai` SDK |
| **Input** | Age, gender, medical history and all visit records |
| **Output** | JSON with `summary`, `important_findings`, `missing_information`, `unclear_information` |
| **Guardrails** | Prompt forbids invented facts, assumptions and treatment advice |
| **Saved as** | `DRAFT`, pending doctor review |

Uploaded PDFs are stored for viewing. Their contents are **not** currently read by the AI.

---

## 🏗 Architecture

```mermaid
flowchart LR
    U[Nurse / Doctor / Admin] --> B[Browser<br/>Django templates + Bootstrap]
    B --> D[Django<br/>auth and role checks]
    D --> A[accounts]
    D --> P[patients]
    D --> R[medical_records]
    D --> F[documents]
    D --> AI[ai_assistant]
    A & P & R & F & AI --> DB[(SQLite)]
    F --> M[(Local media storage)]
    AI <--> G[Google Gemini API]
```

### Data model

```mermaid
erDiagram
    USER ||--o{ PATIENT : registers
    PATIENT ||--o| MEDICAL_HISTORY : has
    PATIENT ||--o{ VISIT : has
    PATIENT ||--o{ MEDICAL_DOCUMENT : has
    PATIENT ||--o{ AI_SUMMARY : has
    VISIT |o--o{ MEDICAL_DOCUMENT : "may link"
    USER ||--o{ AI_SUMMARY : generates
```

## 🔄 Workflow

```mermaid
flowchart TD
    A[Register patient] --> B[Record history and visit]
    B --> C[Upload PDF reports]
    C --> D[Doctor generates AI summary]
    D --> E[Draft saved]
    E --> F[Doctor reviews and edits]
    F --> G{Confirmed?}
    G -- No --> F
    G -- Yes --> H[Verified]
```

---

## 📂 Project Structure

```text
MediKiosk-AI/
├── accounts/         # Custom user with roles, login, dashboard, role decorator
├── patients/         # Registration, patient profile, ID card
├── medical_records/  # Medical history and visits
├── documents/        # PDF upload, validation, viewing, deletion
├── ai_assistant/     # Gemini service, summary model, review and verification
├── config/           # Settings and root URLs
├── templates/        # HTML templates
├── .env.example
└── manage.py
```

---

## 🚀 Run It Locally

**Prerequisites:** Python 3.12+, Git and a Gemini API key.

```bash
git clone https://github.com/Dhruv-1810/MediKiosk-AI.git
cd MediKiosk-AI

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env          # Windows: copy .env.example .env
```

Fill in `.env`:

```env
SECRET_KEY=your_django_secret_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Create demo users:** open `http://127.0.0.1:8000/admin/` and add one user with the **Nurse** role and one with the **Doctor** role. A new superuser defaults to the Nurse role.

Then sign in at `http://127.0.0.1:8000/accounts/login/`.

---

## 🖼 Screenshots and Demo

> _Screenshots to be added: Dashboard, Patient Profile, AI Review, ID Card._
>
> _Demo video to be added._

---

## 🌍 Potential Impact

These are intended benefits of a prototype and have not been measured.

- **Patients:** less repeating of their history.
- **Doctors:** a single reviewed overview before or during consultation.
- **Clinics:** consistent, searchable records.
- **Administrators:** a basis for tracking documentation status.

## 🧩 Engineering Decisions and Trade-offs

- **Modular apps:** each domain has its own Django app.
- **Server-rendered UI:** quick to build and simple to run, with less interactivity than a separate frontend.
- **SQLite and local media:** suited to a prototype, not to multi-server deployment.
- **Synchronous AI calls:** simple, but the request waits for Gemini to respond.
- **Protected file access:** reports are served through a role-checked view.

---

## 🗺 Roadmap

_Planned, not yet implemented:_

- [ ] Patient-facing guided intake (touch first, then voice)
- [ ] Indian-language support
- [ ] OCR and AI summaries for uploaded reports
- [ ] Red-flag symptom alerts
- [ ] Medical timeline view
- [ ] Revision workflow for verified summaries
- [ ] Consent capture and audit logs
- [ ] ABHA / FHIR integration
- [ ] Automated tests and production hardening

---

## 👤 Contributors

- [Dhruv-1810](https://github.com/Dhruv-1810)

## ⚠️ Disclaimer

An educational prototype, not a certified medical device. Use fictional data only. AI output can be wrong or incomplete and must be verified by a qualified doctor. The development settings are not suitable for production.
