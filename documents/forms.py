from django import forms
from .models import MedicalDocument


class MedicalDocumentForm(forms.ModelForm):

    class Meta:
        model = MedicalDocument

        fields = [
            'title',
            'file',
            'visit',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter report title'
            }),

            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf'
            }),

            'visit': forms.Select(attrs={
                'class': 'form-select'
            }),
        }


# PDF Validation
    def clean_file(self):
        uploaded_file = self.cleaned_data.get('file')

        if not uploaded_file:
            return uploaded_file

        # Check file extension
        if not uploaded_file.name.lower().endswith('.pdf'):
            raise forms.ValidationError(
                'Only PDF files are allowed.'
            )

        # Maximum file size: 10 MB
        if uploaded_file.size > 10 * 1024 * 1024:
            raise forms.ValidationError(
                'File size cannot exceed 10 MB.'
            )

        # Check PDF file signature
        file_header = uploaded_file.read(5)
        uploaded_file.seek(0)

        if file_header != b'%PDF-':
            raise forms.ValidationError(
                'Invalid PDF file. Please upload a valid PDF.'
            )

        return uploaded_file