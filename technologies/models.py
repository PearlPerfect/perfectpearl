from django.db import models

class Technology(models.Model):
    CATEGORY_CHOICES = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('database', 'Database'),
        ('programming_language', 'Programming Language'),
        ('tool', 'Tool'),
        ('mobile', 'Mobile'),
        ('cloud', 'Cloud'),
        ('devops', 'DevOps'),
        ('data_science', 'Data Science'),
        ('ml', 'Machine Learning'),
        ('web3', 'Web3'),
        ('ai', 'Artificial Intelligence'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField()  # 1-5 scale
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name_plural = "Technologies"
        ordering = ['category', 'order']
    
    def __str__(self):
        return self.name
    @property
    def proficiency_percentage(self):
        """Calculate proficiency as percentage (1-5 scale to 0-100%)"""
        return self.proficiency * 20