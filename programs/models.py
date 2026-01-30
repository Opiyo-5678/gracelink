from django.db import models


class Program(models.Model):
    """Main programs of the organization"""
    PROGRAM_TYPE_CHOICES = [
        ('grasp_academy', 'GRASP Academy'),
        ('elderly_care', 'Elderly Care & Protection'),
        ('youth_empowerment', 'Youth & Women Empowerment'),
        ('community_dev', 'Community Development'),
        ('health_awareness', 'Health & Awareness'),
        ('climate_action', 'Climate Action'),
    ]
    
    name = models.CharField(max_length=200)
    program_type = models.CharField(max_length=50, choices=PROGRAM_TYPE_CHOICES)
    tagline = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    objectives = models.TextField(help_text='Program objectives/goals')
    target_beneficiaries = models.TextField(help_text='Who benefits from this program')
    
    image = models.ImageField(upload_to='programs/')
    icon_class = models.CharField(max_length=50, blank=True, help_text='CSS icon class if using icons')
    
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


class ProgramActivity(models.Model):
    """Specific activities under each program"""
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='activities')
    title = models.CharField(max_length=200)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name_plural = 'Program Activities'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.program.name} - {self.title}"
