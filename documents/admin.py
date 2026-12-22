from django.contrib import admin
from .models import MedicalDocument


@admin.register(MedicalDocument)
class MedicalDocumentAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'patient',
        'uploaded_by',
        'uploaded_at',
    )

    search_fields = (
        'title',
        'patient__full_name',
        'patient__patient_id',
    )

    list_filter = ('uploaded_at',)