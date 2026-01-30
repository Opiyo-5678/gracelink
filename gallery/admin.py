from django.contrib import admin
from .models import GalleryCategory, GalleryImage, GalleryVideo, ImpactStory


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'is_active', 'order', 'uploaded_at']
    list_editable = ['is_featured', 'is_active', 'order']
    list_filter = ['category', 'is_featured', 'is_active']
    search_fields = ['title', 'description']
    date_hierarchy = 'uploaded_at'


@admin.register(GalleryVideo)
class GalleryVideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'is_active', 'order', 'uploaded_at']
    list_editable = ['is_featured', 'is_active', 'order']
    list_filter = ['category', 'is_featured', 'is_active']
    search_fields = ['title', 'description']
    date_hierarchy = 'uploaded_at'


@admin.register(ImpactStory)
class ImpactStoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'person_name', 'location', 'is_featured', 'is_published', 'created_at']
    list_editable = ['is_featured', 'is_published']
    list_filter = ['is_featured', 'is_published', 'created_at']
    search_fields = ['title', 'story', 'person_name']
    date_hierarchy = 'created_at'
