from rest_framework import serializers
from .models import Profile

MAX_PROFILES = 5


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        read_only_fields = ['user']


class CreateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'name', 'is_kid', 'avatar']

    def validate(self, data):
        user = self.context['request'].user

        if user.profiles.count() >= MAX_PROFILES:
            raise serializers.ValidationError("Maximum 5 profiles allowed")

        return data

    def create(self, validated_data):
        user = self.context['request'].user
        return Profile.objects.create(user=user, **validated_data)