from django.urls import path
from .views import *

urlpatterns = [
    path('', AdminDashboardView.as_view()),
    path('users/', UserListView.as_view()),
    path('content/', AdminContentView.as_view()),
]