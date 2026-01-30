from django.db import models


class GalleryCategory(models.Model):
    """Gallery categories"""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name_plural = 'Gallery Categories'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    """Photo gallery"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/photos/')
    category = models.ForeignKey(GalleryCategory, on_delete=models.SET_NULL, null=True, related_name='images')
    
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', '-uploaded_at']
        verbose_name_plural = 'Gallery Images'
    
    def __str__(self):
        return self.title


class GalleryVideo(models.Model):
    """Video gallery"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    youtube_url = models.URLField(help_text='YouTube video URL')
    thumbnail = models.ImageField(upload_to='gallery/video_thumbnails/', blank=True)
    category = models.ForeignKey(GalleryCategory, on_delete=models.SET_NULL, null=True, related_name='videos')
    
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', '-uploaded_at']
    
    def __str__(self):
        return self.title
    
    def get_youtube_embed_url(self):
        """Convert YouTube URL to embed URL"""
        if 'watch?v=' in self.youtube_url:
            video_id = self.youtube_url.split('watch?v=')[1].split('&')[0]
            return f'https://www.youtube.com/embed/{video_id}'
        elif 'youtu.be/' in self.youtube_url:
            video_id = self.youtube_url.split('youtu.be/')[1].split('?')[0]
            return f'https://www.youtube.com/embed/{video_id}'
        return self.youtube_url


class ImpactStory(models.Model):
    """Success stories and impact narratives"""
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True)
    story = models.TextField()
    featured_image = models.ImageField(upload_to='stories/')
    person_name = models.CharField(max_length=200, blank=True, help_text='Name of person in story (optional)')
    location = models.CharField(max_length=100, blank=True)
    
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Impact Stories'
    
    def __str__(self):
        return self.title
