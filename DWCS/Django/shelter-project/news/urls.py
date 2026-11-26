from django.urls import path
from . import views

app_name= "news"

urlpatterns = [
  path('', views.all_posts, name='all_posts'),
]