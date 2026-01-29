# technologies/views.py
from django.views.generic import ListView
from .models import Technology

class TechnologyListView(ListView):
    model = Technology
    template_name = 'technologies/technology_list.html'
    context_object_name = 'technologies'
    
    def get_queryset(self):
        return Technology.objects.all().order_by('category', 'order')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Group technologies by category
        categories = {}
        for tech in context['technologies']:
            if tech.category not in categories:
                categories[tech.category] = []
            categories[tech.category].append(tech)
        
        # Calculate stats
        total_technologies = Technology.objects.count()
        backend_count = Technology.objects.filter(category='backend').count()
        frontend_count = Technology.objects.filter(category='frontend').count()
        
        # Calculate average proficiency
        proficiencies = Technology.objects.values_list('proficiency', flat=True)
        average_proficiency = sum(proficiencies) / len(proficiencies) if proficiencies else 0
        
        context.update({
            'categories': categories,
            'total_technologies': total_technologies,
            'backend_count': backend_count,
            'frontend_count': frontend_count,
            'average_proficiency': round(average_proficiency, 1),
        })
        
        return context