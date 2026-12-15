from django.contrib import admin
from .models import Post

class PostAdmin(admin.ModelAdmin):
    readonly_fields = ['created']
    list_filter = ['author', 'date']
    list_display = ['title', 'author', 'date', 'created']

admin.site.register(Post, PostAdmin)
