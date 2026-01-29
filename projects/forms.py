from django import forms
from .models import Project, ApiEndpoint

class ProjectForm(forms.ModelForm):
    technologies = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter technologies separated by commas'
        }),
        help_text="Enter technologies separated by commas"
    )
    
    features = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter each feature on a new line',
            'rows': 3
        }),
        help_text="Enter each feature on a new line"
    )
    
    highlights = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter each highlight on a new line',
            'rows': 3
        }),
        help_text="Enter each highlight on a new line",
        required=False
    )
    
    challenges = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter each challenge on a new line',
            'rows': 5
        }),
        help_text="Enter each challenge on a new line",
        required=False
    )
    
    lessons_learned = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter each lesson on a new line',
            'rows': 3
        }),
        help_text="Enter each lesson on a new line",
        required=False
    )
    
    screenshots = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter each screenshot URL on a new line',
            'rows': 2
        }),
        help_text="Enter each screenshot URL on a new line",
        required=False
    )
    
    class Meta:
        model = Project
        fields = [
            'title', 'slug', 'description', 'long_description',
            'technologies', 'features', 'status', 'github_url',
            'live_demo_url', 'documentation_url', 'category',
            'complexity', 'stage', 'type',
            'screenshots', 'video_demo_url', 'highlights',
            'challenges', 'lessons_learned'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'long_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'github_url': forms.URLInput(attrs={'class': 'form-control'}),
            'live_demo_url': forms.URLInput(attrs={'class': 'form-control'}),
            'documentation_url': forms.URLInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'complexity': forms.Select(attrs={'class': 'form-control'}),
            'stage': forms.NumberInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-control'}),
            # 'image_url': forms.URLInput(attrs={'class': 'form-control'}),
            'video_demo_url': forms.URLInput(attrs={'class': 'form-control'}),
        }
    
    def clean_technologies(self):
        technologies = self.cleaned_data['technologies']
        if technologies:
            # Split by comma and strip whitespace
            tech_list = [tech.strip() for tech in technologies.split(',') if tech.strip()]
            return tech_list
        return []
    
    def clean_features(self):
        features = self.cleaned_data['features']
        if features:
            # Split by newline and strip whitespace
            feature_list = [feature.strip() for feature in features.split('\n') if feature.strip()]
            return feature_list
        return []
    
    def clean_highlights(self):
        highlights = self.cleaned_data['highlights']
        if highlights:
            highlight_list = [h.strip() for h in highlights.split('\n') if h.strip()]
            return highlight_list
        return []
    
    def clean_challenges(self):
        challenges = self.cleaned_data['challenges']
        if challenges:
            challenge_list = [c.strip() for c in challenges.split('\n') if c.strip()]
            return challenge_list
        return []
    
    def clean_lessons_learned(self):
        lessons = self.cleaned_data['lessons_learned']
        if lessons:
            lesson_list = [l.strip() for l in lessons.split('\n') if l.strip()]
            return lesson_list
        return []
    
    def clean_screenshots(self):
        screenshots = self.cleaned_data['screenshots']
        if screenshots:
            screenshot_list = [s.strip() for s in screenshots.split('\n') if s.strip()]
            return screenshot_list
        return []


class ApiEndpointForm(forms.ModelForm):
    class Meta:
        model = ApiEndpoint
        fields = '__all__'
        widgets = {
            'project': forms.Select(attrs={'class': 'form-control'}),
            'method': forms.Select(attrs={'class': 'form-control'}),
            'path': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'request_body': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'response': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'example_request': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'example_response': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }