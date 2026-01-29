from django.db import models
from django.utils import timezone

class Experience(models.Model):
    COMPANY_CATEGORIES = [
        ('tech', 'Technology'),
        ('fintech', 'Fintech'),
        ('ai', 'AI/ML'),
        ('edu', 'Education'),
        ('consulting', 'Consulting'),
        ('startup', 'Startup'),
    ]
    
    ROLE_TYPES = [
        ('full-time', 'Full Time'),
        ('part-time', 'Part Time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
        ('freelance', 'Freelance'),
    ]
    
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    company_category = models.CharField(max_length=20, choices=COMPANY_CATEGORIES, default='tech')
    role_type = models.CharField(max_length=20, choices=ROLE_TYPES, default='full-time')
    location = models.CharField(max_length=100, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    currently_working = models.BooleanField(default=False)
    description = models.TextField()
    responsibilities = models.TextField(help_text="Enter each responsibility on a new line")
    technologies_used = models.CharField(max_length=500, help_text="Comma-separated list of technologies")
    achievements = models.TextField(blank=True, help_text="Enter each achievement on a new line")
    link = models.URLField(blank=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_date', 'display_order']
        verbose_name_plural = "Experiences"
    
    def __str__(self):
        return f"{self.title} at {self.company}"
    
    @property
    def duration(self):
        """Calculate the duration of the experience"""
        end = self.end_date if not self.currently_working else timezone.now().date()
        delta = end - self.start_date
        
        years = delta.days // 365
        months = (delta.days % 365) // 30
        
        if years > 0:
            return f"{years} yr{'' if years == 1 else 's'} {months} mo{'' if months == 1 else 's'}"
        return f"{months} month{'' if months == 1 else 's'}"
    
    @property
    def responsibilities_list(self):
        """Convert responsibilities text to list"""
        return [r.strip() for r in self.responsibilities.split('\n') if r.strip()]
    
    @property
    def achievements_list(self):
        """Convert achievements text to list"""
        return [a.strip() for a in self.achievements.split('\n') if a.strip()]
    
    @property
    def technologies_list(self):
        """Convert technologies string to list"""
        return [t.strip() for t in self.technologies_used.split(',') if t.strip()]