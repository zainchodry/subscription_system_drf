from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from .models import Profile
from .serializers import ProfileSerializer, CreateProfileSerializer


# 🔹 List Profiles
class ProfileListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        profiles = Profile.objects.filter(user=request.user)
        serializer = ProfileSerializer(profiles, many=True)
        return Response(serializer.data)


# 🔹 Create Profile
class CreateProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = CreateProfileSerializer(data=request.data, context={'request': request})

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


# 🔹 Retrieve / Update / Delete Profile
class ProfileDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, user, pk):
        try:
            return Profile.objects.get(id=pk, user=user)
        except Profile.DoesNotExist:
            return None

    def get(self, request, pk):
        profile = self.get_object(request.user, pk)
        if not profile:
            return Response({"error": "Not found"}, status=404)

        serializer = ProfileSerializer(profile)
        return Response(serializer.data)

    def put(self, request, pk):
        profile = self.get_object(request.user, pk)
        if not profile:
            return Response({"error": "Not found"}, status=404)

        serializer = ProfileSerializer(profile, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        profile = self.get_object(request.user, pk)
        if not profile:
            return Response({"error": "Not found"}, status=404)

        profile.delete()
        return Response({"msg": "Deleted"}, status=204)


# 🔹 Profile Switch (Important Netflix Feature 🔥)
class SwitchProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        profile = Profile.objects.filter(id=pk, user=request.user).first()

        if not profile:
            return Response({"error": "Profile not found"}, status=404)

        request.session['active_profile'] = profile.id

        return Response({
            "msg": "Profile switched",
            "active_profile": profile.id
        })