from django.contrib import admin
from .models import Experience

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'role_type', 'start_date', 'end_date', 'currently_working', 'display_order', 'is_active']
    list_filter = ['role_type', 'company_category', 'currently_working', 'is_active']
    search_fields = ['title', 'company', 'description', 'technologies_used']
    list_editable = ['display_order', 'is_active']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'company', 'company_logo', 'company_category', 'role_type')
        }),
        ('Employment Details', {
            'fields': ('location', 'start_date', 'end_date', 'currently_working', 'link')
        }),
        ('Content', {
            'fields': ('description', 'responsibilities', 'achievements', 'technologies_used')
        }),
        ('Display Settings', {
            'fields': ('display_order', 'is_active')
        }),
    )
    ordering = ['-start_date', 'display_order']