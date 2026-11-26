from django.shortcuts import render
from .models import Post

# Create your views here.
def all_posts(request):
  news = Post.objects.order_by('-date')
  return render(request, 'news/all_posts.html',{'news':news})