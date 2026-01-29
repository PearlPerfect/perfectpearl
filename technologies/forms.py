from django import forms
from .models import Technology

class TechnologyForm(forms.ModelForm):
    class Meta:
        model = Technology
        fields = ['name', 'icon', 'category', 'proficiency', 'order']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Django, React, AWS'
            }),
            'icon': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., fa-python, fa-react, fa-aws'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'proficiency': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '5'
            }),
            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Display order (lower numbers first)'
            }),
        }
    
    def clean_proficiency(self):
        proficiency = self.cleaned_data.get('proficiency')
        if proficiency < 1 or proficiency > 5:
            raise forms.ValidationError("Proficiency must be between 1 and 5")
        return proficiency

class BulkTechnologyForm(forms.Form):
    technologies_data = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 10,
            'placeholder': 'Format:\nName,Icon,Category,Proficiency(1-5),Order\nExample:\nDjango,fa-python,backend,4,1\nReact,fa-react,frontend,5,2\nPostgreSQL,fa-database,database,4,3'
        }),
        help_text="Enter each technology on a new line in format: Name,Icon,Category,Proficiency,Order"
    )
    
    def clean_technologies_data(self):
        data = self.cleaned_data['technologies_data']
        lines = [line.strip() for line in data.split('\n') if line.strip()]
        
        if not lines:
            raise forms.ValidationError("Please enter at least one technology")
        
        technologies = []
        errors = []
        
        for i, line in enumerate(lines, 1):
            parts = [part.strip() for part in line.split(',')]
            
            if len(parts) != 5:
                errors.append(f"Line {i}: Expected 5 values, got {len(parts)}")
                continue
            
            name, icon, category, proficiency_str, order_str = parts
            
            # Validate category
            valid_categories = dict(Technology.CATEGORY_CHOICES).keys()
            if category not in valid_categories:
                errors.append(f"Line {i}: Invalid category '{category}'. Valid options: {', '.join(valid_categories)}")
                continue
            
            # Validate proficiency
            try:
                proficiency = int(proficiency_str)
                if proficiency < 1 or proficiency > 5:
                    errors.append(f"Line {i}: Proficiency must be between 1-5")
                    continue
            except ValueError:
                errors.append(f"Line {i}: Proficiency must be a number")
                continue
            
            # Validate order
            try:
                order = int(order_str)
            except ValueError:
                errors.append(f"Line {i}: Order must be a number")
                continue
            
            technologies.append({
                'name': name,
                'icon': icon,
                'category': category,
                'proficiency': proficiency,
                'order': order,
            })
        
        if errors:
            raise forms.ValidationError("\n".join(errors))
        
        return technologies