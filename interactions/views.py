from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from .models import ContentInteraction
from .serializers import InteractionSerializer


# 🔹 Like / Dislike Toggle
class InteractionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = InteractionSerializer(data=request.data)

        if serializer.is_valid():
            content = serializer.validated_data['content']
            action = serializer.validated_data['action']

            interaction, created = ContentInteraction.objects.get_or_create(
                user=request.user,
                content=content
            )

            interaction.action = action
            interaction.save()

            return Response({"msg": f"{action} saved"})

        return Response(serializer.errors, status=400)


# 🔹 Get Likes / Dislikes Count
class ContentReactionStats(APIView):
    def get(self, request, content_id):
        likes = ContentInteraction.objects.filter(
            content_id=content_id,
            action='like'
        ).count()

        dislikes = ContentInteraction.objects.filter(
            content_id=content_id,
            action='dislike'
        ).count()

        return Response({
            "likes": likes,
            "dislikes": dislikes
        })