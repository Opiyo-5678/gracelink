from django.contrib import admin
from .models import Program, ProgramActivity


class ProgramActivityInline(admin.TabularInline):
    model = ProgramActivity
    extra = 1


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'program_type', 'is_featured', 'is_active', 'order']
    list_editable = ['is_featured', 'is_active', 'order']
    list_filter = ['program_type', 'is_featured', 'is_active']
    search_fields = ['name', 'description']
    inlines = [ProgramActivityInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'program_type', 'tagline', 'description')
        }),
        ('Details', {
            'fields': ('objectives', 'target_beneficiaries', 'image', 'icon_class')
        }),
        ('Display Options', {
            'fields': ('is_active', 'is_featured', 'order')
        }),
    )


@admin.register(ProgramActivity)
class ProgramActivityAdmin(admin.ModelAdmin):
    list_display = ['title', 'program', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    list_filter = ['program', 'is_active']
    search_fields = ['title', 'description']
