from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from content.models import Content
from subscriptions.models import UserSubscription
from interactions.models import ContentInteraction

from .permissions import IsAdminUserCustom

User = get_user_model()


# 🔹 Dashboard Stats
class AdminDashboardView(APIView):
    permission_classes = [IsAdminUserCustom]

    def get(self, request):
        total_users = User.objects.count()
        total_content = Content.objects.count()
        total_subscriptions = UserSubscription.objects.filter(is_active=True).count()

        total_likes = ContentInteraction.objects.filter(action='like').count()

        return Response({
            "users": total_users,
            "content": total_content,
            "active_subscriptions": total_subscriptions,
            "total_likes": total_likes
        })


# 🔹 User List
class UserListView(APIView):
    permission_classes = [IsAdminUserCustom]

    def get(self, request):
        users = User.objects.all().values('id', 'email', 'is_staff')
        return Response(users)


# 🔹 Content Management
class AdminContentView(APIView):
    permission_classes = [IsAdminUserCustom]

    def get(self, request):
        content = Content.objects.all().values()
        return Response(content)

    def delete(self, request, pk):
        Content.objects.filter(id=pk).delete()
        return Response({"msg": "Deleted"})