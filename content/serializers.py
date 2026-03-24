from rest_framework import serializers
from .models import Content, Genre, Episode


# 🔹 Genre
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'


# 🔹 Episode
class EpisodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Episode
        fields = '__all__'


# 🔹 Content List Serializer (Lightweight)
class ContentListSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True)

    class Meta:
        model = Content
        fields = ['id', 'title', 'content_type', 'thumbnail']


# 🔹 Content Detail Serializer
class ContentDetailSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True)
    episodes = EpisodeSerializer(many=True)

    class Meta:
        model = Content
        fields = '__all__'