from django.db import models
from django.conf import settings
from datetime import timedelta
from django.utils.timezone import now

User = settings.AUTH_USER_MODEL


# 🔹 Subscription Plan
class SubscriptionPlan(models.Model):
    PLAN_TYPES = (
        ('basic', 'Basic'),
        ('standard', 'Standard'),
        ('premium', 'Premium'),
    )

    name = models.CharField(max_length=50, choices=PLAN_TYPES, unique=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    max_profiles = models.IntegerField(default=1)
    video_quality = models.CharField(max_length=50)  # 480p, 720p, 1080p

    duration_days = models.IntegerField(default=30)

    def __str__(self):
        return self.name


# 🔹 User Subscription
class UserSubscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)

    start_date = models.DateTimeField(default=now)
    end_date = models.DateTimeField()

    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.end_date:
            self.end_date = self.start_date + timedelta(days=self.plan.duration_days)
        super().save(*args, **kwargs)

    def is_valid(self):
        return self.is_active and self.end_date > now()

    def __str__(self):
        return f"{self.user} - {self.plan}"