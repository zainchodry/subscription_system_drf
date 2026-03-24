from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from django.utils.timezone import now

from .models import SubscriptionPlan, UserSubscription
from .serializers import *


# 🔹 List Plans
class PlanListView(APIView):
    def get(self, request):
        plans = SubscriptionPlan.objects.all()
        serializer = SubscriptionPlanSerializer(plans, many=True)
        return Response(serializer.data)


# 🔹 Subscribe User
class SubscribeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = CreateSubscriptionSerializer(data=request.data)

        if serializer.is_valid():
            plan_id = serializer.validated_data['plan_id']

            try:
                plan = SubscriptionPlan.objects.get(id=plan_id)

                # deactivate old subscription
                UserSubscription.objects.filter(user=request.user).update(is_active=False)

                subscription = UserSubscription.objects.create(
                    user=request.user,
                    plan=plan,
                    start_date=now(),
                    end_date=now() + plan.duration_days * 1
                )

                return Response({"msg": "Subscribed successfully"})

            except SubscriptionPlan.DoesNotExist:
                return Response({"error": "Invalid plan"}, status=404)

        return Response(serializer.errors, status=400)


# 🔹 My Subscription
class MySubscriptionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        subscription = UserSubscription.objects.filter(user=request.user).last()

        if not subscription:
            return Response({"msg": "No subscription"})

        serializer = UserSubscriptionSerializer(subscription)
        return Response(serializer.data)


# 🔹 Cancel Subscription
class CancelSubscriptionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        subscription = UserSubscription.objects.filter(
            user=request.user,
            is_active=True
        ).last()

        if not subscription:
            return Response({"error": "No active subscription"}, status=400)

        subscription.is_active = False
        subscription.save()

        return Response({"msg": "Subscription cancelled"})