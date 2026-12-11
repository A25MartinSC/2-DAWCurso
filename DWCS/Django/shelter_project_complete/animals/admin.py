from django.contrib import admin
from .models import Animal

# Register your models here.
class AnimalAdmin(admin.ModelAdmin):
 readonly_fields = ()
 list_display = ('name', 'species', 'user', 'adopted_date')
 list_filter = ('species', 'user')

admin.site.register(Animal, AnimalAdmin)