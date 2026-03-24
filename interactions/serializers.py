from rest_framework import serializers
from .models import ContentInteraction


class InteractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentInteraction
        fields = ['id', 'content', 'action']