from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from documents.models import MedicalDocument
from ai_assistant.models import AISummary
from medical_records.models import MedicalHistory
from django.db.models import Q
from .forms import StaffRegistrationForm

# Register Doctor, Nurse
def register_view(request):

    if request.method == 'POST':

        form = StaffRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            messages.success(
                request,
                'Registration successful! You can now log in.'
            )

            return redirect('login')

    else:
        form = StaffRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


def logout_view(request):

    logout(request)
    return redirect('login')


# Dashboard View

@login_required
def dashboard_view(request):

    # Dashboard statistics
    total_patients = Patient.objects.count()

    pending_drafts = AISummary.objects.filter(
        status='DRAFT'
    ).count()

    verified_summaries = AISummary.objects.filter(
        status='VERIFIED'
    ).count()

    total_reports = MedicalDocument.objects.count()

    # Get search and status filters
    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '').strip()

    # Fetch patients
    patients = Patient.objects.all().order_by('-created_at')

    # Search by Patient ID, Name or Phone
    if search_query:
        patients = patients.filter(
            Q(patient_id__icontains=search_query) |
            Q(full_name__icontains=search_query) |
            Q(phone_number__icontains=search_query)
        )

    patient_rows = []

    for patient in patients:

        # Get latest visit
        latest_visit = patient.visits.order_by(
            '-visit_date'
        ).first()

        # Get latest AI summary
        latest_summary = patient.ai_summaries.order_by(
            '-created_at'
        ).first()

        # Get allergies safely
        try:
            allergies = patient.medical_history.allergies
        except MedicalHistory.DoesNotExist:
            allergies = ''

        # AI summary status
        if latest_summary:
            ai_status = latest_summary.status
        else:
            ai_status = 'NOT_GENERATED'

        # Store patient information
        patient_rows.append({
            'patient': patient,
            'allergies': allergies,
            'latest_visit': latest_visit,
            'ai_status': ai_status,
        })

    # Filter by latest AI summary status
    if status_filter:
        patient_rows = [
            row for row in patient_rows
            if row['ai_status'] == status_filter
        ]

    context = {
        'total_patients': total_patients,
        'pending_drafts': pending_drafts,
        'verified_summaries': verified_summaries,
        'total_reports': total_reports,
        'patient_rows': patient_rows,
        'search_query': search_query,
        'status_filter': status_filter,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )
