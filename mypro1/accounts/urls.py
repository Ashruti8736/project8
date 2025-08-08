from rest_framework import serializers
from .models import blogs

class Blogserializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = blogs
        fields = '__all__'