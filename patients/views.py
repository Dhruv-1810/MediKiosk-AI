from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from .forms import PatientRegistrationForm
from .models import Patient
from medical_records.models import MedicalHistory


@role_required('NURSE', 'DOCTOR', 'ADMIN')
def register_patient_view(request):

    if request.method == 'POST':

        form = PatientRegistrationForm(request.POST)

        if form.is_valid():

            patient = form.save(commit=False)

            # Assign currently logged-in user
            patient.created_by = request.user

            # Save patient to database
            patient.save()

            messages.success(
                request,
                f'Patient registered successfully! '
                f'Patient ID: {patient.patient_id}'
            )

            return redirect('dashboard')

    else:
        form = PatientRegistrationForm()

    context = {
        'form': form,
    }

    return render(request, 'patients/register_patient.html', context)


# Patient Details View
@role_required('NURSE', 'DOCTOR', 'ADMIN')
def patient_detail_view(request, patient_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    # Get medical history
    try:
        medical_history = patient.medical_history
    except MedicalHistory.DoesNotExist:
        medical_history = None

    # Get all visits
    visits = patient.visits.order_by('-visit_date')

    # Get uploaded PDF documents
    documents = patient.documents.order_by('-uploaded_at')

    # Get AI summaries
    summaries = patient.ai_summaries.order_by('-created_at')

    context = {
        'patient': patient,
        'medical_history': medical_history,
        'visits': visits,
        'documents': documents,
        'summaries': summaries,
    }

    return render(request, 'patients/patient_detail.html', context)


# Patient ID Card
@role_required('DOCTOR', 'NURSE', 'ADMIN')
def patient_id_card_view(request, patient_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    context = {
        'patient': patient,
    }

    return render(request, 'patients/patient_id_card.html', context)