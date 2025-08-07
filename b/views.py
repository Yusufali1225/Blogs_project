from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import AllowAny

from b.models import Blogs, Contact
from b.permissions import IsAdminUserOrReadOnly
from b.serializers import BlogsSerializer, ContactSerializer


class BlogsList(generics.ListAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer
    permission_classes = [AllowAny]

class BlogsCreate(generics.CreateAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer
    permission_classes = [IsAdminUserOrReadOnly]

class BlogsUpdate(generics.UpdateAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer
    permission_classes = [IsAdminUserOrReadOnly]

class BlogsDestroy(generics.DestroyAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializer
    permission_classes = [IsAdminUserOrReadOnly]


class ContactList(generics.ListAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [AllowAny]

class ContactCreate(generics.CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsAdminUserOrReadOnly]

class ContactUpdate(generics.UpdateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsAdminUserOrReadOnly]

class ContactDestroy(generics.DestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsAdminUserOrReadOnly]

