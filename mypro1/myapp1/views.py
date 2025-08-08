
from django.shortcuts import render
from .models import blogs
from .serializer import Blogserializer
from rest_framework import viewsets



class BlogViewSet(viewsets.ModelViewSet):
    queryset = blogs.objects.all()
    serializer_class = Blogserializer