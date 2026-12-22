from google import genai
from django.conf import settings
import json
from datetime import date
from google.genai import types
from .models import AISummary
from django.db import transaction


# Gemini model
GEMINI_MODEL = "gemini-3.5-flash-lite"


def generate_ai_response(prompt):
    """
    Sends a prompt to Gemini and returns its text response.
    """

    client = genai.Client(
        api_key=settings.GEMINI_API_KEY
    )

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return response.text

    finally:
        client.close()



# AI Summary
def generate_patient_history_summary(patient):

    # Get patient's medical history
    try:
        history = patient.medical_history
    except Exception:
        history = None

    # Get all patient visits
    visits = patient.visits.order_by('-visit_date')

    # Calculate patient's age
    today = date.today()
    age = today.year - patient.date_of_birth.year

    if (today.month, today.day) < (
        patient.date_of_birth.month,
        patient.date_of_birth.day
    ):
        age -= 1

    # Prepare medical history information
    if history:
        medical_history = f"""
        Past Medical History: {history.past_medical_history}
        Current Medications: {history.current_medications}
        Allergies: {history.allergies}
        Family History: {history.family_history}
        Personal History: {history.personal_history}
        Additional Notes: {history.additional_notes}
        """
    else:
        medical_history = "No medical history record is available."

    # Prepare visit information
    visit_information = ""

    for visit in visits:
        visit_information += f"""
        Visit Date: {visit.visit_date.strftime('%d-%m-%Y')}
        Chief Complaint: {visit.chief_complaint}
        Symptoms: {visit.symptoms}
        Clinical Notes: {visit.clinical_notes}
        -------------------------
        """

    if not visit_information:
        visit_information = "No previous visit records available."

    # Create AI prompt
    prompt = f"""
    You are a medical documentation assistant.

    Prepare a medical history summary using only the
    information provided below.

    Patient Information:
    Age: {age}
    Gender: {patient.get_gender_display()}

    Medical History:
    {medical_history}

    Previous Visit Records:
    {visit_information}

    Instructions:
    1. Summarize the recorded medical history clearly.
    2. Highlight important documented findings.
    3. Identify missing medical information.
    4. Identify unclear or incomplete information.
    5. Never invent medical facts or diagnoses.
    6. Do not recommend treatment or medication.
    7. Do not make assumptions.
    8. If information is unavailable, clearly mention it.
    9. This is a draft for doctor review, not a diagnosis.

    Return ONLY valid JSON with these four keys:

    {{
        "summary": "Medical history summary",
        "important_findings": "Important documented findings",
        "missing_information": "Missing information",
        "unclear_information": "Unclear information"
    }}
    """

    # Send information to Gemini
    client = genai.Client(
        api_key=settings.GEMINI_API_KEY
    )

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        result = json.loads(response.text)

        return result

    finally:
        client.close()


# Saved Patient history AI summary
@transaction.atomic
def save_patient_history_summary(patient, user):
    result = generate_patient_history_summary(patient)

    generated_summary = f"""
MEDICAL HISTORY SUMMARY

{result.get('summary', '')}

IMPORTANT FINDINGS

{result.get('important_findings', '')}
"""

    ai_summary = AISummary.objects.create(
        patient=patient,
        summary_type='HISTORY',
        status='DRAFT',
        generated_summary=generated_summary.strip(),
        missing_information=result.get('missing_information', ''),
        unclear_information=result.get('unclear_information', ''),
        generated_by=user
    )

    return ai_summary