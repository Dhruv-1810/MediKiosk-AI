from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from patients.models import Patient
from .models import MedicalHistory, Visit
from .forms import MedicalHistoryForm, VisitForm


@role_required('DOCTOR', 'NURSE', 'ADMIN')
def add_medical_history_view(request, patient_id):

    # Find the patient
    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    # Check whether medical history already exists
    medical_history = MedicalHistory.objects.filter(
        patient=patient
    ).first()

    if request.method == 'POST':

        form = MedicalHistoryForm(
            request.POST,
            instance=medical_history
        )

        if form.is_valid():

            history = form.save(commit=False)

            # Connect history to the selected patient
            history.patient = patient
            history.save()

            messages.success(
                request,
                'Medical history saved successfully!'
            )

            return redirect('patient_detail', patient_id=patient.patient_id)

    else:
        form = MedicalHistoryForm(
            instance=medical_history
        )

    context = {
        'form': form,
        'patient': patient,
        'medical_history': medical_history,
    }

    return render(request, 'medical_records/add_medical_history.html', context)


# Visit View
@role_required('DOCTOR', 'NURSE', 'ADMIN')
def add_visit_view(request, patient_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    if request.method == 'POST':
        form = VisitForm(request.POST)

        if form.is_valid():
            visit = form.save(commit=False)
            visit.patient = patient
            visit.recorded_by = request.user
            visit.save()

            messages.success(request, 'Patient visit recorded successfully!')

            return redirect('patient_detail', patient_id=patient.patient_id)

    else:
        form = VisitForm()

    context = {
        'form': form,
        'patient': patient,
    }

    return render(request, 'medical_records/add_visit.html', context)


# Patient Visit Details
@role_required('DOCTOR', 'NURSE', 'ADMIN')
def visit_detail_view(request, patient_id, visit_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    visit = get_object_or_404(
        Visit,
        id=visit_id,
        patient=patient
    )

    context = {
        'patient': patient,
        'visit': visit,
    }

    return render(request, 'medical_records/visit_detail.html', context)