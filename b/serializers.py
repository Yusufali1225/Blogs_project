from rest_framework import serializers
from .models import *


class BlogsSerializer(serializers.ModelSerializer):
    class Meta():
        model = Blogs
        fields = "__all__"

class ContactSerializer(serializers.ModelSerializer):
    class Meta():
        model = Contact
        fields = "__all__"
