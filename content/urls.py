from django.urls import path
from .views import *

urlpatterns = [
    path('', ContentListView.as_view()),
    path('<int:pk>/', ContentDetailView.as_view()),

    path('trending/', TrendingContentView.as_view()),
    path('kids/', KidsContentView.as_view()),
]