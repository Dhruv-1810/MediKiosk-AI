from django.contrib import admin
from .models import MedicalHistory, Visit

@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ('patient', 'updated_at')
    search_fields = ('patient__full_name', 'patient__patient_id')


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):

    list_display = (
        'patient',
        'visit_date',
        'recorded_by',
    )

    search_fields = (
        'patient__full_name',
        'patient__patient_id',
        'chief_complaint',
    )

    list_filter = ('visit_date',)