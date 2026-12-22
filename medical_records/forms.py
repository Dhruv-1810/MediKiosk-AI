from django import forms
from .models import MedicalHistory, Visit


class MedicalHistoryForm(forms.ModelForm):

    class Meta:
        model = MedicalHistory

        fields = [
            'past_medical_history',
            'current_medications',
            'allergies',
            'family_history',
            'personal_history',
            'additional_notes',
        ]

        widgets = {

            'past_medical_history': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter previous diseases, surgeries, or medical conditions'
            }),

            'current_medications': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter currently prescribed medications'
            }),

            'allergies': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter known drug, food, or other allergies. Include unknown status if not assessed.'
            }),

            'family_history': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter relevant family medical history'
            }),

            'personal_history': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter relevant personal and lifestyle history'
            }),

            'additional_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter any additional medical information'
            }),

        }


# Visit Records
class VisitForm(forms.ModelForm):
    class Meta:
        model = Visit
        fields = [
            'chief_complaint',
            'symptoms',
            'clinical_notes',
        ]

        widgets = {
            'chief_complaint': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Enter the main reason for the visit'
            }),

            'symptoms': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter patient symptoms'
            }),

            'clinical_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter doctor or nurse observations'
            }),
        }