from django.contrib import admin
from .models import VolunteerApplication


@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'area_of_interest', 'status', 'created_at']
    list_filter = ['status', 'area_of_interest', 'availability', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'skills', 'motivation']
    list_editable = ['status']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone', 'location')
        }),
        ('Volunteer Details', {
            'fields': ('area_of_interest', 'availability', 'skills', 'motivation', 'previous_experience', 'how_did_you_hear')
        }),
        ('Application Status', {
            'fields': ('status', 'notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
