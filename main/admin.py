from django.contrib import admin
from .models import Category, Author, Movie

admin.site.register([Category, Author, Movie])
class Home(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)


