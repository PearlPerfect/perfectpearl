from django.views.generic import TemplateView, View
from django.shortcuts import render
from projects.models import Project
from technologies.models import Technology
from contacts.models import Contact
from certifications.models import Certification
from experiences.models import Experience  # Add this import

class HomeView(TemplateView):
    template_name = 'home/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            # Get stats from database
            total_projects = Project.objects.count()
            hng_projects = Project.objects.filter(type='hng').count()
            total_technologies = Technology.objects.count()
            
            # Get recent projects (6 most recent)
            recent_projects = Project.objects.all().order_by('-created_at')[:6]
            
        except Exception as e:
            # Fallback values if database is not ready
            print(f"Database error: {e}")
            total_projects = 17
            hng_projects = 8
            total_technologies = Technology.objects.count() if Technology.objects.exists() else 25
            recent_projects = []
        
        context.update({
            'total_projects': total_projects,
            'hng_projects': hng_projects,
            'total_technologies': total_technologies,
            'recent_projects': recent_projects,
        })
        
        return context


class AboutView(View):
    def get(self, request):
        experiences = Experience.objects.filter(is_active=True).order_by('-start_date', 'display_order')
        certifications = Certification.objects.filter(is_active=True).order_by('-issue_date', 'display_order')[:6]
        total_projects = Project.objects.count()
        context = {
            'total_projects': total_projects,  
            'experiences': experiences,
            'certifications': certifications,
        }
        return render(request, 'home/about.html', context)


class CertificationsView(TemplateView):
    template_name = 'home/certifications.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        certifications = Certification.objects.filter(is_active=True).order_by('-issue_date', 'display_order')
        context['certifications'] = certifications
        return context


# class ApiDocsView(TemplateView):
#     template_name = 'api_docs.html'