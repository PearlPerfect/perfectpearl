from django.contrib import admin
from .models import Technology

@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order', 'icon']
    list_filter = ['category']
    search_fields = ['name', 'icon']
    list_editable = ['proficiency', 'order', 'icon']
    ordering = ['category', 'order']