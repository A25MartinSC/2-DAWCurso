from django.shortcuts import redirect, render, get_object_or_404
from django.db.models import Q, Avg, Max, Min, Count
from .forms import ReviewForm

from .models import *

# Create your views here.

def home(request):
    return render(request, 'book_outlet/home.html')

def add_review_v1(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = Review(
                book = book,
                user_name = form.cleaned_data['username'],
                review_text = form.cleaned_data['review_text'],
                rating=form.cleaned_data['rating']
            )
            review.save()
            return redirect('book_outlet:thank_you')
    else:
        form = ReviewForm()
    return render (request, 'book_outlet/review_form.html', {'form':form, 'book':book})

def thankYouView(request):
    return render(request, 'book_outlet/thank_you.html')

def queries(request):
    context = {
        'all_books': Book.objects.all(),
        'bestsellers': Book.objects.filter(is_bestselling=True),
        'fails': Book.objects.filter(is_bestselling=False),
        'one_book': Book.objects.filter(pk=1).first(),
        'rating4': Book.objects.filter(rating__gte=4),
        # gte es greater than / equal
        'potter': Book.objects.filter(title__icontains='potter'),
        # i es para que ignore mayusculas o minusculas
        'startsWithThe': Book.objects.filter(title__startswith='The'),
        'rating_range_1_3': Book.objects.filter(rating__range=(1,3)),
        'nullAuthor': Book.objects.filter(author__isnull = True),
        'orderRatingMostToLeast': Book.objects.order_by('-rating', 'title',)[:7],
        'and_query': Book.objects.filter(rating__gte=4, is_bestselling=True),
        'or_query': Book.objects.filter(Q(rating=5) | Q(title__icontains='potter')),
        'notRating5':Book.objects.filter(~Q(rating = 5)),
        'mixedQuery': Book.objects.filter(Q(title__icontains='potter') & (Q(is_bestselling = True)) | (Q(rating__gt = 3))),

        #Querys across relationships
        'books_by_rowling':Book.objects.filter(author__last_name = 'Rowling'),
        'books_from_madrid_authors': Book.objects.filter(author__address__city = 'Madrid'),
        'books_published_in_spain': Book.objects.filter(published_countries__code='ES'),

        #Queries across relationships (backwards: using related_name)
        'authors_with_bestsellers': Author.objects.filter(books__is_bestselling=True).distinct(),
        'countries_with_rowling': Country.objects.filter(books__author__last_name='Rowling').distinct(),
        'books_with_5_star_review':Book.objects.filter(reviews__rating=5).distinct(),

        #Aggregation
        'stats': Book.objects.aggregate(
            avg_rating=Avg('rating'),
            max_rating=Max('rating'),
            min_rating=Min('rating'),
            num_books=Count('id'),
        ),

        #Task 1
        'books_4_not_bestsellers': Book.objects.filter(rating__gte=4, is_bestselling=False),
        'books_published_france_uk': Book.objects.filter(Q(published_countries__code='FR') | Q(published_countries__code='GB')).distinct(),
        'authors_without_address':Author.objects.filter(address__isnull=True),
        # 'number_reviews_and_average_rating':Author.objects.annotate(books__reviews__rating),
        'reviews_nomvember_newest_to_oldest': Review.objects.filter(created__month=11 , created__year=2026).order_by('-created')
    }
    return render(request, 'book_outlet/queries.html', context)