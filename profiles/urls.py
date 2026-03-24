from django.urls import path
from .views import *

urlpatterns = [
    path('', ProfileListView.as_view()),
    path('create/', CreateProfileView.as_view()),
    path('<int:pk>/', ProfileDetailView.as_view()),
    path('switch/<int:pk>/', SwitchProfileView.as_view()),
]