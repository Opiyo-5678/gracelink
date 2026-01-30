from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import GalleryImage, GalleryVideo, GalleryCategory, ImpactStory


def gallery(request):
    """Photo and video gallery"""
    images = GalleryImage.objects.filter(is_active=True)
    videos = GalleryVideo.objects.filter(is_active=True)
    categories = GalleryCategory.objects.all()
    
    category_id = request.GET.get('category')
    if category_id:
        images = images.filter(category_id=category_id)
        videos = videos.filter(category_id=category_id)
    
    context = {
        'images': images[:12],  # Show 12 images
        'videos': videos[:6],   # Show 6 videos
        'categories': categories,
    }
    return render(request, 'gallery/gallery.html', context)


def stories(request):
    """Impact stories listing"""
    stories = ImpactStory.objects.filter(is_published=True)
    
    paginator = Paginator(stories, 6)  # 6 stories per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
    }
    return render(request, 'gallery/stories.html', context)


def story_detail(request, pk):
    """Individual impact story"""
    story = get_object_or_404(ImpactStory, pk=pk, is_published=True)
    
    # Get related stories
    related_stories = ImpactStory.objects.filter(
        is_published=True
    ).exclude(id=story.id)[:3]
    
    context = {
        'story': story,
        'related_stories': related_stories,
    }
    return render(request, 'gallery/story_detail.html', context)
