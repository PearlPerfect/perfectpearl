from django.contrib import admin
from .models import Project, ApiEndpoint

class ApiEndpointInline(admin.TabularInline):
    model = ApiEndpoint
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'type', 'created_at')
    list_filter = ('category', 'status', 'type', 'created_at')
    search_fields = ('title', 'description', 'long_description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ApiEndpointInline]
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'long_description')
        }),
        ('Categorization', {
            'fields': ('category', 'complexity', 'type', 'status', 'stage')
        }),
        ('Features and Technologies', {
            'fields': ('features', 'technologies')
        }),
        ('URLs', {
            'fields': ('github_url', 'live_demo_url', 'documentation_url')
        }),
        ('Media', {
            'fields': ('image_url', 'screenshots', 'video_demo_url')
        }),
        ('Additional Information', {
            'fields': ('highlights', 'challenges', 'lessons_learned')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(ApiEndpoint)
class ApiEndpointAdmin(admin.ModelAdmin):
    list_display = ('method', 'path', 'project')
    list_filter = ('method', 'project')
    search_fields = ('path', 'description')