from django.urls import path
from .views import *

urlpatterns = [
    path('plans/', PlanListView.as_view()),
    path('subscribe/', SubscribeView.as_view()),
    path('my-subscription/', MySubscriptionView.as_view()),
    path('cancel/', CancelSubscriptionView.as_view()),
]