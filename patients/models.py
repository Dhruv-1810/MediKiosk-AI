from django.db import models
from django.conf import settings
from django.utils import timezone
import uuid

class Patient(models.Model):
    GENDER_CHOICES = [
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('OTHER', 'Other'),
        ('UNDISCLOSED', 'Prefer not to say'),
    ]

    # Generates Patient ID
    patient_id = models.CharField(
        max_length=30,
        unique=True,
        editable=False
    )

    # Personal Info
    full_name = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    gender = models.CharField(
        max_length=15,
        choices=GENDER_CHOICES
    )

    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(
        max_length=15,
        blank=True
    )

    # Created By (Nurse / Doctor)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='registered_patients'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.patient_id:
            year = timezone.now().year
            unique_code = uuid.uuid4().hex[:8].upper()

            self.patient_id = f"MED-{year}-{unique_code}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_id} - {self.full_name}"
