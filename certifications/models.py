# certifications/models.py
from django.db import models

class Certification(models.Model):
    ISSUER_CHOICES = [
        ('aws', 'AWS'),
        ('microsoft', 'Microsoft'),
        ('google', 'Google'),
        ('coursera', 'Coursera'),
        ('linkedin', 'LinkedIn Learning'),
        ('udemy', 'Udemy'),
        ('hng', 'HNG Internship'),
        ('others', 'Others'),
    ]
    
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=50, choices=ISSUER_CHOICES, default='others')
    issuer_logo = models.ImageField(upload_to='certification_logos/', blank=True, null=True)
    credential_id = models.CharField(max_length=100, blank=True)
    credential_url = models.URLField(blank=True)
    issue_date = models.DateField()
    expiration_date = models.DateField(null=True, blank=True)
    does_not_expire = models.BooleanField(default=False)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='intermediate')
    description = models.TextField(blank=True)
    skills = models.CharField(max_length=500, help_text="Comma-separated list of skills")
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-issue_date', 'display_order']
        verbose_name_plural = "Certifications"
    
    def __str__(self):
        return f"{self.title} - {self.get_issuer_display()}"
    
    @property
    def skills_list(self):
        """Convert skills string to list"""
        return [s.strip() for s in self.skills.split(',') if s.strip()]
    
    @property
    def is_expired(self):
        """Check if certification is expired"""
        if self.does_not_expire:
            return False
        if not self.expiration_date:
            return False
        from datetime import date
        return date.today() > self.expiration_date
    
    @property
    def status(self):
        """Get certification status"""
        if self.is_expired:
            return 'expired'
        if self.does_not_expire:
            return 'valid'
        from datetime import date
        if self.expiration_date and self.expiration_date > date.today():
            return 'valid'
        return 'expired'