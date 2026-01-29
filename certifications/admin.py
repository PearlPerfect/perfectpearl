from django.contrib import admin
from .models import Certification

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['title', 'issuer', 'issue_date', 'expiration_date', 'level', 'is_active', 'display_order']
    list_filter = ['issuer', 'level', 'is_active']
    search_fields = ['title', 'issuer', 'description', 'skills']
    list_editable = ['is_active', 'display_order']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'issuer', 'issuer_logo', 'level')
        }),
        ('Credential Details', {
            'fields': ('credential_id', 'credential_url', 'issue_date', 'expiration_date', 'does_not_expire')
        }),
        ('Content', {
            'fields': ('description', 'skills')
        }),
        ('Display Settings', {
            'fields': ('display_order', 'is_active')
        }),
    )
    ordering = ['-issue_date']