from django.db import models


class VolunteerApplication(models.Model):
    """Volunteer registration applications"""
    INTEREST_CHOICES = [
        ('education', 'Education & Mentorship'),
        ('elderly_care', 'Elderly Care & Support'),
        ('health', 'Health & Awareness Campaigns'),
        ('fundraising', 'Fundraising & Resource Mobilization'),
        ('admin', 'Administrative Support'),
        ('tech', 'Technical/IT Support'),
        ('other', 'Other'),
    ]
    
    AVAILABILITY_CHOICES = [
        ('weekdays', 'Weekdays'),
        ('weekends', 'Weekends'),
        ('flexible', 'Flexible'),
        ('full_time', 'Full Time'),
    ]
    
    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=200, help_text='City/Town')
    
    # Volunteer Details
    area_of_interest = models.CharField(max_length=50, choices=INTEREST_CHOICES)
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES)
    skills = models.TextField(help_text='Skills and expertise you can offer')
    motivation = models.TextField(help_text='Why do you want to volunteer with us?')
    
    # Additional
    previous_experience = models.TextField(blank=True, help_text='Previous volunteering experience (optional)')
    how_did_you_hear = models.CharField(max_length=200, blank=True)
    
    # Status
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('contacted', 'Contacted'),
        ('declined', 'Declined'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, help_text='Admin notes')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.get_area_of_interest_display()}"
