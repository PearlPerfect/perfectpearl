from django.db import models
from django.utils.text import slugify

class Project(models.Model):
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('in-progress', 'In Progress'),
        ('planned', 'Planned'),
    ]
    
    CATEGORY_CHOICES = [
        ('api', 'API'),
        ('microservice', 'Microservice'),
        ('ai', 'AI'),
        ('authentication', 'Authentication'),
        ('payment', 'Payment'),
        ('web', 'Web'),
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('devops', 'DevOps'),
        ('data_science', 'Data Science'),
        ('ml', 'Machine Learning'),
        ('web3', 'Web3'),
        ('ai', 'Artificial Intelligence'),
        ('mobile', 'Mobile'),
        ('tool', 'Tool'),
        ('database', 'Database'),
    ]
    
    COMPLEXITY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    TYPE_CHOICES = [
        ('hng', 'HNG'),
        ('personal', 'Personal'),
        ('client', 'Client'),
        ('open-source', 'Open Source'),
    ]
    
    # Basic Information
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    long_description = models.TextField()
    
    # Features and Technologies
    features = models.JSONField(default=list)  # List of strings
    technologies = models.JSONField(default=list)  # List of technology names
    
    # URLs and Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    github_url = models.URLField(blank=True, null=True)
    live_demo_url = models.URLField(blank=True, null=True)
    documentation_url = models.URLField(blank=True, null=True)
    
    # Categorization
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    complexity = models.CharField(max_length=20, choices=COMPLEXITY_CHOICES)
    stage = models.IntegerField(blank=True, null=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    
    # Media
    # image_url = models.URLField(blank=True, null=True)
    screenshots = models.JSONField(default=list, blank=True)  # List of image URLs
    video_demo_url = models.URLField(blank=True, null=True)
    
    # Additional Information
    highlights = models.JSONField(default=list, blank=True)
    challenges = models.JSONField(default=list, blank=True)
    lessons_learned = models.JSONField(default=list, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['category']),
            models.Index(fields=['type']),
            models.Index(fields=['status']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title


class ApiEndpoint(models.Model):
    METHOD_CHOICES = [
        ('GET', 'GET'),
        ('POST', 'POST'),
        ('PUT', 'PUT'),
        ('DELETE', 'DELETE'),
        ('PATCH', 'PATCH'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='endpoints')
    method = models.CharField(max_length=10, choices=METHOD_CHOICES)
    path = models.CharField(max_length=200)
    description = models.TextField()
    request_body = models.JSONField(blank=True, null=True)
    response = models.JSONField()
    example_request = models.TextField(blank=True, null=True)
    example_response = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.method} {self.path}"