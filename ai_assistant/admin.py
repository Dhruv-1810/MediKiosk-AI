from django.contrib import admin
from .models import AISummary


@admin.register(AISummary)
class AISummaryAdmin(admin.ModelAdmin):

    list_display = (
        'patient',
        'summary_type',
        'status',
        'generated_by',
        'reviewed_by',
        'created_at',
    )

    search_fields = (
        'patient__patient_id',
        'patient__full_name',
    )

    list_filter = (
        'summary_type',
        'status',
        'created_at',
    )