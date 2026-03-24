from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from subscriptions.permissions import HasActiveSubscription
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Content
from .serializers import ContentListSerializer, ContentDetailSerializer
from .filters import ContentFilter


# 🔹 Content List API
class ContentListView(ListAPIView):
    queryset = Content.objects.all().order_by('-created_at')
    serializer_class = ContentListSerializer
    permission_classes = [HasActiveSubscription]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ContentFilter

    search_fields = ['title']
    ordering_fields = ['release_date']


# 🔹 Content Detail API
class ContentDetailView(RetrieveAPIView):
    queryset = Content.objects.all()
    serializer_class = ContentDetailSerializer
    permission_classes = [AllowAny]


# 🔥 Trending Content
class TrendingContentView(ListAPIView):
    serializer_class = ContentListSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Content.objects.order_by('-created_at')[:10]


# 🔥 Kids Content Filter (Profile-based logic)
class KidsContentView(ListAPIView):
    serializer_class = ContentListSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Content.objects.filter(is_kid_friendly=True)