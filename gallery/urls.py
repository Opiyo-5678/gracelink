from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.gallery, name='gallery'),
    path('stories/', views.stories, name='stories'),
    path('stories/<int:pk>/', views.story_detail, name='story_detail'),
]
