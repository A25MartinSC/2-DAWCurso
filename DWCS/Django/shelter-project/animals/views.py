from django.shortcuts import render
from .models import Animal
from news.models import Post

# Create your views here.
def home(request):
  animals = Animal.objects.filter(adopted = False).order_by('-arrival_date')
  latest_posts = Post.objects.order_by('-date')
  return render(request, 'animals/home.html',
  {'animals':animals,
  'latest_posts':latest_posts})

def detail(request):
  return render(request, 'animals/detail.html')

