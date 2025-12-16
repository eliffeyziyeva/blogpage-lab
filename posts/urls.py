from django.urls import path
from .views import tags_list

urlpatterns = [
    path('tags/', tags_list, name='tags'),
]
