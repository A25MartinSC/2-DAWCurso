from django.urls import path
from . import views

app_name= "news"

urlpatterns = [
  path('', views.all_posts, name='all_posts'),
  path('<int:post_id>/', views.detail, name='detail'),
  path('create/', views.create_post, name='create_post'),
  path('edit/<int:post_id>', views.edit_post, name='edit_post'),
  path('delete/<int:post_id>', views.delete_post, name='delete_post'),
]