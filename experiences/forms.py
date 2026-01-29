from django import forms
from .models import Experience
from django.core.exceptions import ValidationError

class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'responsibilities': forms.Textarea(attrs={'rows': 6}),
            'achievements': forms.Textarea(attrs={'rows': 6}),
            'technologies_used': forms.TextInput(attrs={
                'placeholder': 'e.g., Python, Django, React, AWS'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        currently_working = cleaned_data.get('currently_working')
        end_date = cleaned_data.get('end_date')
        
        if currently_working and end_date:
            raise ValidationError("Cannot have both 'Currently Working' and an end date.")
        
        if not currently_working and not end_date:
            raise ValidationError("End date is required if not currently working.")
        
        return cleaned_data