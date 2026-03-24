from rest_framework import serializers
from .models import SubscriptionPlan, UserSubscription


# 🔹 Plan Serializer
class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = '__all__'


# 🔹 User Subscription Serializer
class UserSubscriptionSerializer(serializers.ModelSerializer):
    plan = SubscriptionPlanSerializer()

    class Meta:
        model = UserSubscription
        fields = '__all__'


# 🔹 Create Subscription
class CreateSubscriptionSerializer(serializers.Serializer):
    plan_id = serializers.IntegerField()