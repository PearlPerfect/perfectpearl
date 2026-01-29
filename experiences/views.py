from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.urls import reverse
from .models import Experience
from .forms import ExperienceForm
from django.http import JsonResponse
from django.core.paginator import Paginator

# Check if user is staff/admin
def is_staff(user):
    return user.is_staff

# Public view to display experiences
def experience_list(request):
    experiences = Experience.objects.filter(is_active=True).order_by('-start_date')
    
    # Group by company category for display
    categories = {}
    for exp in experiences:
        if exp.company_category not in categories:
            categories[exp.company_category] = []
        categories[exp.company_category].append(exp)
    
    context = {
        'experiences': experiences,
        'categories': categories,
        'total_experience_years': calculate_total_experience_years(),
    }
    return render(request, 'experiences/experience_list.html', context)

# Admin views
@login_required
@user_passes_test(is_staff)
def experience_create(request):
    if request.method == 'POST':
        form = ExperienceForm(request.POST, request.FILES)
        if form.is_valid():
            experience = form.save()
            messages.success(request, 'Experience added successfully!')
            return redirect('experience_list')
    else:
        form = ExperienceForm()
    
    return render(request, 'experiences/experience_form.html', {
        'form': form,
        'title': 'Add New Experience'
    })

@login_required
@user_passes_test(is_staff)
def experience_update(request, pk):
    experience = get_object_or_404(Experience, pk=pk)
    
    if request.method == 'POST':
        form = ExperienceForm(request.POST, request.FILES, instance=experience)
        if form.is_valid():
            form.save()
            messages.success(request, 'Experience updated successfully!')
            return redirect('experience_list')
    else:
        form = ExperienceForm(instance=experience)
    
    return render(request, 'experiences/experience_form.html', {
        'form': form,
        'title': 'Edit Experience',
        'experience': experience
    })

@login_required
@user_passes_test(is_staff)
def experience_delete(request, pk):
    experience = get_object_or_404(Experience, pk=pk)
    
    if request.method == 'POST':
        experience.delete()
        messages.success(request, 'Experience deleted successfully!')
        return redirect('experience_list')
    
    return render(request, 'experiences/experience_confirm_delete.html', {
        'experience': experience
    })

# API endpoint for AJAX operations
@login_required
@user_passes_test(is_staff)
def experience_toggle_active(request, pk):
    if request.method == 'POST' and request.is_ajax():
        experience = get_object_or_404(Experience, pk=pk)
        experience.is_active = not experience.is_active
        experience.save()
        return JsonResponse({
            'success': True,
            'is_active': experience.is_active
        })
    return JsonResponse({'success': False})

# Helper function
def calculate_total_experience_years():
    from django.db.models import Q
    from datetime import date
    
    experiences = Experience.objects.filter(is_active=True)
    total_days = 0
    
    for exp in experiences:
        end = exp.end_date if exp.end_date else date.today()
        total_days += (end - exp.start_date).days
    
    years = total_days // 365
    months = (total_days % 365) // 30
    
    if years >= 1:
        return f"{years}+ years"
    elif months >= 1:
        return f"{months}+ months"
    return "Less than a month"