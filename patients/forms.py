
from django import forms
from .models import Patient


class PatientRegistrationForm(forms.ModelForm):

    class Meta:
        model = Patient

        fields = [
            'full_name',
            'date_of_birth',
            'gender',
            'phone_number',
            'email',
            'address',
            'emergency_contact',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter patient full name'
                }
            ),

            'gender': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'phone_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email address'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Enter patient address'
                }
            ),

            'emergency_contact': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter emergency contact'
                }
            ),
        }
