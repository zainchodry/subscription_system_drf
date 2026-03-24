import django_filters
from .models import Content


class ContentFilter(django_filters.FilterSet):
    genre = django_filters.CharFilter(field_name='genres__name', lookup_expr='icontains')
    type = django_filters.CharFilter(field_name='content_type')
    is_kid = django_filters.BooleanFilter(field_name='is_kid_friendly')

    class Meta:
        model = Content
        fields = ['genre', 'type', 'is_kid']