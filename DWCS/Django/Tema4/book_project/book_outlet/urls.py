from django.urls import path
from . import views

app_name = 'book_outlet'

urlpatterns = [
 path('', views.home, name="home"),
 path('queries/', views.queries, name="queries"),
 path('books/<int:pk>/review-v1', views.add_review_v1, name="add_review_v1"),
 path('thank-you/', views.thankYouView , name='thank_you'),
]