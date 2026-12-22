from django import forms
from .models import AISummary


class AISummaryReviewForm(forms.ModelForm):

    class Meta:
        model = AISummary

        fields = [
            'generated_summary',
            'missing_information',
            'unclear_information',
        ]

        widgets = {
            'generated_summary': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
            }),

            'missing_information': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
            }),

            'unclear_information': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
            }),
        }
