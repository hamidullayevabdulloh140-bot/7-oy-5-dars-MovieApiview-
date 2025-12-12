from django.shortcuts import render, get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Category, Movie, Author
from .serializers import MovieSerializer, CategorySerializer, AuthorSerializer

@api_view(["GET"])
def home_view(request):
    movies = Movie.objects.all()
    ser = MovieSerializer(movies, many=True)

    return Response({"message":ser.data})

@api_view(['DELETE'])
def DeleteAiView(request, pk):
    movies = get_object_or_404(Movie, pk=pk)
    movies.delete()
    return Response({"message":"Movie delete"}, status=status.HTTP_200_OK)


@api_view(["PUT", "PATCH"])
def UpdateApiView(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    ser = MovieSerializer(movie, status.HTTP_200_OK)
    if ser.is_valid():
        ser.save()
        return Response(ser.data)
    return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def CreateApiView(request):
    ser = MovieSerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response(ser.data, status=status.HTTP_201_CREATED)
    return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def DetailApiView(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    ser = MovieSerializer(Movie)
    return Response(ser.data)