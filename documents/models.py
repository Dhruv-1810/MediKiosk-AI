from django.db import models
from django.conf import settings

def medical_document_path(instance, filename):
    return f"medical_reports/{instance.patient.patient_id}/{filename}"

class MedicalDocument(models.Model):
    patient = models.ForeignKey(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='documents'
    )

    # Associate report with a hospital visit
    visit = models.ForeignKey(
        'medical_records.Visit',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='documents'
    )

    title = models.CharField(max_length=200)

    # Uploaded PDF report
    file = models.FileField(
        upload_to=medical_document_path
    )

    original_filename = models.CharField(max_length=255)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='uploaded_documents'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.patient.full_name}"
