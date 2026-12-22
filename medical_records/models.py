from django.db import models
from django.conf import settings

class MedicalHistory(models.Model):
    patient = models.OneToOneField(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='medical_history'
    )

    past_medical_history = models.TextField(blank=True)
    current_medications = models.TextField(blank=True)
    allergies = models.TextField(blank=True)
    family_history = models.TextField(blank=True)
    personal_history = models.TextField(blank=True)
    additional_notes = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Medical History - {self.patient.full_name}"


# Patient Visit to Hospital

class Visit(models.Model):

    patient = models.ForeignKey(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='visits'
    )

    visit_date = models.DateTimeField(auto_now_add=True)
    chief_complaint = models.TextField()
    symptoms = models.TextField(blank=True)
    clinical_notes = models.TextField(blank=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='recorded_visits'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Visit - {self.patient.full_name} - {self.visit_date.date()}"