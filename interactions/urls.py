from django.urls import path
from .views import *

urlpatterns = [
    path('', InteractionView.as_view()),
    path('stats/<int:content_id>/', ContentReactionStats.as_view()),
]