from django.db import models
from django.conf import settings

class AISummary(models.Model):

    SUMMARY_TYPE_CHOICES = [
        ('HISTORY', 'Medical History'),
        ('REPORT', 'Medical Report'),
    ]

    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('VERIFIED', 'Verified'),
        ('REVISION', 'Needs Revision'),
    ]

    patient = models.ForeignKey(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='ai_summaries'
    )

    visit = models.ForeignKey(
        'medical_records.Visit',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ai_summaries'
    )

    document = models.ForeignKey(
        'documents.MedicalDocument',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ai_summaries'
    )

    summary_type = models.CharField(
        max_length=10,
        choices=SUMMARY_TYPE_CHOICES
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='DRAFT'
    )

    generated_summary = models.TextField()
    missing_information = models.TextField(blank=True)
    unclear_information = models.TextField(blank=True)

    generated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='generated_summaries'
    )

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='reviewed_summaries'
    )

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    last_edited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='edited_ai_summaries'
    )

    last_edited_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.patient.patient_id} - {self.summary_type}"