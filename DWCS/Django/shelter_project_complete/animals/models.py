from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Animal(models.Model):
  name = models.CharField(max_length=100)
  species = models.CharField(max_length=30)
  age = models.IntegerField()
  description = models.TextField()
  photo = models.ImageField(upload_to='animals/images/')
  arrival_date = models.DateField()
  user = models.ForeignKey(User, on_delete=models.CASCADE)
  adopted_date = models.DateTimeField(null=True, blank = True)
  
  
  def __str__(self):
    return self.name