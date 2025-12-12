from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class Author(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class Movie(models.Model):
    title = models.CharField(max_length=200)
    desc = models.TextField()
    video = models.URLField(blank=True, null=True)
    poster = models.FileField(upload_to='movies', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.ManyToManyField(Author, related_name='movies')
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
