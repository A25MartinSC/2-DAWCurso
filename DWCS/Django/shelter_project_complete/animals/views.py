from django.shortcuts import render, get_object_or_404
from .models import Animal
from news.models import Post

# Create your views here.
def home(request):
  animals = Animal.objects.filter(adopted_date__isnull=True).order_by('-arrival_date')
  latest_posts = Post.objects.order_by('-date')
  return render(request, 'animals/home.html',
  {'animals':animals,
  'latest_posts':latest_posts})

def detail(request, animal_id):
  animal = get_object_or_404(Animal, pk=animal_id)
  return render(request, 'animals/detail.html', {'animal': animal})


