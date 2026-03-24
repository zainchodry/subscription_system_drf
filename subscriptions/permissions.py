from rest_framework.permissions import BasePermission
from django.utils.timezone import now
from .models import UserSubscription


class HasActiveSubscription(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        subscription = UserSubscription.objects.filter(
            user=request.user,
            is_active=True,
            end_date__gt=now()
        ).last()

        return subscription is not None