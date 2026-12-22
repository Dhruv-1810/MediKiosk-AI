from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from patients.models import Patient
from .forms import MedicalDocumentForm
from django.http import FileResponse
from .models import MedicalDocument
from django.views.decorators.http import require_POST


# Upload Documents(PDF)
@role_required('DOCTOR', 'NURSE', 'ADMIN')
def upload_document_view(request, patient_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    if request.method == 'POST':

        form = MedicalDocumentForm(
            request.POST,
            request.FILES
        )

        # Show only this patient's visits
        form.fields['visit'].queryset = patient.visits.all()

        if form.is_valid():

            document = form.save(commit=False)

            document.patient = patient
            document.uploaded_by = request.user
            document.original_filename = request.FILES['file'].name

            document.save()

            messages.success(
                request,
                'Medical report uploaded successfully!'
            )

            return redirect('patient_detail', patient_id=patient.patient_id)

    else:
        form = MedicalDocumentForm()

        # Show only this patient's visits
        form.fields['visit'].queryset = patient.visits.all()

    context = {
        'form': form,
        'patient': patient,
    }

    return render(request, 'documents/upload_document.html', context)


# View Documrnts
@role_required('DOCTOR', 'NURSE', 'ADMIN')
def view_document_pdf(request, patient_id, document_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    document = get_object_or_404(
        MedicalDocument,
        id=document_id,
        patient=patient
    )

    return FileResponse(
        document.file.open('rb'),
        content_type='application/pdf',
        as_attachment=False,
        filename=document.original_filename
    )

# Delete Document
@role_required('DOCTOR', 'NURSE', 'ADMIN')
@require_POST
def delete_document_view(request, patient_id, document_id):
    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    document = get_object_or_404(
        MedicalDocument,
        id=document_id,
        patient=patient
    )

    # Delete the actual PDF file from storage
    document.file.delete(save=False)

    # Delete from database
    document.delete()

    messages.success(
        request,
        'Medical report deleted successfully!'
    )

    return redirect('patient_detail', patient_id=patient.patient_id)