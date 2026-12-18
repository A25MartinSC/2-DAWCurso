from django.shortcuts import render
from .models import *
from django.db.models import Q, Avg, Max, Min,Count

# Create your views here.
def home(request):
  return render(request, 'book_outlet/home.html')

def queries(request):
  context={
    #BASIC QUERIES
    'all_books': Book.objects.all(),

    'bestsellers': Book.objects.filter(is_bestselling=True),

    'Notbestsellers': Book.objects.filter(is_bestselling=False),

    'one_book': Book.objects.filter(pk=1).first(),

    # CONDITIONS on queries

    'ratingAlto': Book.objects.filter(rating__gte=4),
    #gte = greater than equal

    'booksPotter': Book.objects.filter(title__icontains='potter'),
    #La 'i' hace que se ignoren mayus o minus

    'booksThe': Book.objects.filter
    (title__startswith='The'),

    'ratingBajo': Book.objects.filter(rating__range=(1, 3)),

    'noAuthor': Book.objects.filter(author__isnull=True),

    'top3': Book.objects.order_by('-rating','title')[:3],

    #AND / OR
    'andquery': Book.objects.filter(rating__gte=4, is_bestselling=True),

    'orquery': Book.objects.filter(Q(rating=5) | Q(title__icontains='potter')),

    'notquery': Book.objects.filter(~Q(rating=5)),

    'mixedquery': Book.objects.filter(Q(title__icontains='potter') & (Q(is_bestselling=True)) | Q(rating=3)),

    #Queries across relationships

    'booksRowling': Book.objects.filter(author__last_name='Rowling'),

    'booksMadrid': Book.objects.filter(author__address__city='Madrid'),

    'booksSpain': Book.objects.filter(published_countries__code='ES'),

    #Queries across relationships(backwards)

    'authorsBestsellers': Author.objects.filter(books__is_bestselling=True).distinct(),

    'countryRowling': Country.objects.filter(books__author__last_name='Rowling').distinct(),

    'reviews5': Book.objects.filter(reviews__rating=5).distinct(),

    #AGREGATION

    'stats': Book.objects.aggregate(
      avg_rating=Avg('rating'),
      max_rating=Max('rating'),
      min_rating=Min('rating'),
      num_books=Count('id'),
    ),
  }
  return render(request, 'book_outlet/queries.html', context)