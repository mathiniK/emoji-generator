from django.urls import path
from . import views

urlpatterns = [
    path('emoji-stories/', views.story_list, name='emoji-story_list'),
    path('emoji-stories/create/', views.emoji_story_view, name='emoji-story_create'),
    path('emoji-stories/<int:story_id>/', views.emoji_story_like, name='emoji-story_like'),
]