from rest_framework import serializers

from .models import Movie, Author, Category

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author 
        fields = "__all__"


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"
    

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"