from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.views.decorators.http import require_POST
from accounts.decorators import role_required
from patients.models import Patient
from .services import save_patient_history_summary
from django.utils import timezone
from .models import AISummary
from .forms import AISummaryReviewForm

@role_required('DOCTOR')
@require_POST
def generate_patient_summary_view(request, patient_id):

    patient = get_object_or_404(
        Patient,
        patient_id=patient_id
    )

    try:
        summary = save_patient_history_summary(
            patient,
            request.user
        )

        messages.success(
            request,
            "AI medical summary generated successfully!"
        )

    except Exception as e:
        messages.error(
            request,
            f"Unable to generate AI summary: {e}"
        )

    return redirect(
        'patient_detail',
        patient_id=patient.patient_id
    )


# Doctor can edit AI summary

@role_required('DOCTOR')
def review_ai_summary_view(request, summary_id):

    summary = get_object_or_404(
        AISummary,
        id=summary_id
    )

    if summary.status == 'VERIFIED':
        messages.info(
            request,
            "This summary has already been verified."
        )
        return redirect(
            'patient_detail',
            patient_id=summary.patient.patient_id
        )

    if request.method == 'POST':

        form = AISummaryReviewForm(
            request.POST,
            instance=summary
        )

        if form.is_valid():

            edited_summary = form.save(commit=False)
            edited_summary.last_edited_by = request.user
            edited_summary.last_edited_at = timezone.now()
            edited_summary.save()

            messages.success(
                request,
                "AI summary changes saved successfully!"
            )

            return redirect(
                'review_ai_summary',
                summary_id=summary.id
            )

    else:
        form = AISummaryReviewForm(instance=summary)

    return render(
        request,
        'ai_assistant/review_summary.html',
        {
            'form': form,
            'summary': summary,
        }
    )




# Doctor Verification

@role_required('DOCTOR')
@require_POST
def verify_ai_summary_view(request, summary_id):

    summary = get_object_or_404(
        AISummary,
        id=summary_id
    )

    # Prevent re-verification
    if summary.status == 'VERIFIED':

        messages.info(
            request,
            "This summary is already verified."
        )

        return redirect(
            'patient_detail',
            patient_id=summary.patient.patient_id
        )

    # Validate doctor confirmation
    if request.POST.get('confirm_review') != 'yes':

        messages.error(
            request,
            "Please confirm that you have reviewed the summary before verification."
        )

        return redirect(
            'review_ai_summary',
            summary_id=summary.id
        )

    # Record verification
    summary.status = 'VERIFIED'
    summary.reviewed_by = request.user
    summary.reviewed_at = timezone.now()

    summary.save(update_fields=[
        'status',
        'reviewed_by',
        'reviewed_at',
        'updated_at'
    ])

    messages.success(
        request,
        "AI medical summary verified successfully!"
    )

    return redirect(
        'patient_detail',
        patient_id=summary.patient.patient_id
    )
