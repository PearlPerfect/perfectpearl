# dashboard/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import View, TemplateView, CreateView, UpdateView, DeleteView
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from django.db.models import Count
from django.urls import reverse_lazy
from django.db import transaction
from projects.models import Project
from technologies.models import Technology
from technologies.forms import TechnologyForm, BulkTechnologyForm
from experiences.models import Experience
from certifications.models import Certification

class DashboardLoginView(TemplateView):
    template_name = 'dashboard/login.html'
    
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return super().get(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                next_url = request.GET.get('next', 'dashboard')
                return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
        return render(request, self.template_name, {'form': form})

class DashboardLogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'You have been logged out successfully.')
        return redirect('dashboard-login')

class DashboardRedirectView(View):
    """Redirect to dashboard home if authenticated, else to login"""
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return redirect('dashboard-login')

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get statistics
        context['stats'] = {
            'total_projects': Project.objects.count(),
            'total_technologies': Technology.objects.count(),
            'total_experiences': Experience.objects.count(),
            'total_certifications': Certification.objects.count(),
            'projects_by_status': dict(Project.objects.values_list('status').annotate(count=Count('id'))),
            'technologies_by_category': dict(Technology.objects.values_list('category').annotate(count=Count('id'))),
        }
        
        # Recent activities
        context['recent_projects'] = Project.objects.all().order_by('-created_at')[:5]
        context['recent_technologies'] = Technology.objects.all().order_by('-id')[:5]
        context['user'] = self.request.user
        
        return context

class DashboardTechnologiesView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/technologies.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['technologies'] = Technology.objects.all().order_by('category', 'order')
        context['categories'] = Technology.CATEGORY_CHOICES
        return context

class DashboardProjectsView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/projects.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.all().order_by('-created_at')
        return context

class DashboardExperiencesView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/experiences.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['experiences'] = Experience.objects.all().order_by('-start_date')
        return context

class DashboardCertificationsView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/certifications.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['certifications'] = Certification.objects.all().order_by('-issue_date')
        return context

# Technology CRUD views for dashboard
class DashboardTechnologyCreateView(LoginRequiredMixin, CreateView):
    model = Technology
    form_class = TechnologyForm
    template_name = 'dashboard/forms/technology_form.html'
    success_url = reverse_lazy('dashboard-technologies')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Create Technology'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, f'Technology "{form.instance.name}" created successfully!')
        return super().form_valid(form)

class DashboardTechnologyUpdateView(LoginRequiredMixin, UpdateView):
    model = Technology
    form_class = TechnologyForm
    template_name = 'dashboard/forms/technology_form.html'
    success_url = reverse_lazy('dashboard-technologies')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f'Edit {self.object.name}'
        context['technology'] = self.object
        return context
    
    def form_valid(self, form):
        messages.success(self.request, f'Technology "{form.instance.name}" updated successfully!')
        return super().form_valid(form)

class DashboardTechnologyDeleteView(LoginRequiredMixin, DeleteView):
    model = Technology
    template_name = 'dashboard/confirm_delete.html'
    success_url = reverse_lazy('dashboard-technologies')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object_type'] = 'technology'
        context['back_url'] = 'dashboard-technologies'
        return context
    
    def delete(self, request, *args, **kwargs):
        technology = self.get_object()
        messages.success(request, f'Technology "{technology.name}" deleted successfully!')
        return super().delete(request, *args, **kwargs)

class DashboardTechnologyBulkCreateView(LoginRequiredMixin, View):
    template_name = 'dashboard/forms/bulk_technology_form.html'
    
    def get(self, request):
        form = BulkTechnologyForm()
        return render(request, self.template_name, {
            'form': form,
            'title': 'Bulk Create Technologies'
        })
    
    def post(self, request):
        form = BulkTechnologyForm(request.POST)
        
        if form.is_valid():
            technologies = form.cleaned_data['technologies_data']
            created_count = 0
            
            with transaction.atomic():
                for tech_data in technologies:
                    if not Technology.objects.filter(name=tech_data['name']).exists():
                        Technology.objects.create(**tech_data)
                        created_count += 1
            
            if created_count > 0:
                messages.success(request, f'Successfully created {created_count} technology(ies)!')
            else:
                messages.info(request, 'No new technologies were created (they may already exist).')
            
            return redirect('dashboard-technologies')
        
        return render(request, self.template_name, {
            'form': form,
            'title': 'Bulk Create Technologies'
        })