from django.shortcuts import render
from django.views.generic import ListView
from .models import Certification

class CertificationListView(ListView):
    model = Certification
    template_name = 'certifications/certification_list.html'
    context_object_name = 'certifications'
    
    def get_queryset(self):
        return Certification.objects.filter(is_active=True).order_by('-issue_date', 'display_order')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        certifications = self.get_queryset()
        
        # Calculate stats
        context['total_certifications'] = certifications.count()
        context['aws_certifications'] = certifications.filter(issuer='aws').count()
        context['google_certifications'] = certifications.filter(issuer='google').count()
        context['advanced_certifications'] = certifications.filter(level='advanced').count()
        
        return context