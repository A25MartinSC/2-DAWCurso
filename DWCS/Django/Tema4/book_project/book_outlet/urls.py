from . import views
from django.urls import path

app_name = 'book_outlet'

urlpatterns = [
    path('', views.home, name='home'),
    path('queries/', views.queries, name='queries'),
]