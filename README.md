# MediKiosk AI

AI-Powered Patient Medical History Management System

MediKiosk AI is a Django-based web application designed to simplify patient medical history management in healthcare environments.

The system enables nurses to register patients, maintain medical records, record patient visits, and upload medical reports. It also integrates Google's Gemini AI to generate structured summaries of patient medical histories, helping doctors review important information more efficiently.

AI-generated summaries are provided as drafts and must be reviewed and verified by an authorized doctor.

---

## Features

### 1. Patient Management
- Register new patients through nurse or doctor accounts.
- Automatically generate unique Patient IDs.
- View and manage patient information.
- Search patients using their Patient ID.
- Generate and print digital patient ID cards.

### 2. Medical History Management
- Maintain past medical history.
- Record current medications.
- Store patient allergy information.
- Maintain family and personal medical history.
- Add and manage patient visit records.
- Record chief complaints, symptoms, and clinical notes.

### 3. Medical Document Management
- Upload patient medical reports in PDF format.
- View uploaded medical documents.
- Delete uploaded documents when authorized.
- Validate PDF files before uploading.

### 4. AI-Powered Medical History Summarization
- Generate patient medical history summaries using Google Gemini AI.
- Organize important patient information into readable summaries.
- Identify missing information.
- Highlight unclear or incomplete information.
- Generate AI summaries as drafts for doctor review.

### 5. Doctor Review and Verification
- Doctors can review AI-generated summaries.
- Edit AI-generated drafts.
- Verify reviewed summaries.
- Request revisions when previously verified summaries need further changes.
- Maintain review and verification information.

### 6. Role-Based Authentication
- Separate Nurse and Doctor roles.
- Restrict features based on user roles.
- Protect patient information through authentication and authorization.

### 7. Doctor Dashboard
- View patient statistics.
- Search and filter patient records.
- Access patient information.
- Review AI summary statuses.
- Navigate important patient management features.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend web framework |
| SQLite | Database |
| HTML5 | Web page structure |
| CSS3 | Styling |
| Bootstrap | Responsive UI |
| JavaScript | Frontend interactions |
| Google Gemini API | AI-powered summarization |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control |

---

## Project Structure


MediKiosk-AI/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── decorators.py
│
├── patients/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── medical_records/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── documents/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── ai_assistant/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
├── static/
├── media/
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md


## AI Integration

MediKiosk AI integrates Google's Gemini API to generate summaries from patient medical history information.

The AI assistant helps organize available medical information and identify missing or unclear details.

**AI workflow:**

1. Patient medical information is stored in the database.
2. An authorized doctor requests an AI-generated summary.
3. Gemini processes the supplied information.
4. The generated summary is saved as a draft.
5. The doctor reviews and edits the draft.
6. The doctor verifies the summary after reviewing it.

AI-generated content is intended only as decision-support information and must not replace professional medical judgment.



## Future Improvements

- OCR-based medical report text extraction.
- AI-powered medical report summarization.
- Improved medical timeline visualization.
- Additional security and audit features.
- Production deployment and configuration.

---

## Important Disclaimer

MediKiosk AI is an educational and prototype project developed for learning and demonstration purposes.

- It is not a certified medical application.
- AI-generated summaries may contain errors or incomplete information.
- Doctors must independently review and verify AI-generated content.
- Do not use this prototype with real patient information or for clinical decision-making.
- Proper privacy, security, consent, and regulatory requirements must be addressed before any real-world healthcare deployment.


---

<p align="center">
  Made with ❤️ using Django and Python
</p>
