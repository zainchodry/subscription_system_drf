from django.shortcuts import render
from rest_framework import permissions, status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from . models import *
from . serializers import *
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
import random
import time
from . utils import send_otp_email

OTP_STORAGE = {}
OTP_EXPIRY = 300

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class PasswordChangeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data, raise_exception=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"detail":"Password Change Successfully"}, status=status.HTTP_200_OK)

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        refresh_token = request.data.get('refresh')
        if refresh_token is None:
            return Response({"detail":"Refresh Token is Required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail":"Logout Successfully"}, status=status.HTTP_200_OK)
        except TokenError:
            return Response({"detail":"Invalid Or Expired Token"}, status=status.HTTP_400_BAD_REQUEST)
        
class ForgetPasswordView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        if User.objects.filter(email=email).exists():
            return Response({"detail":"Email Already Exists"}, status=status.HTTP_400_BAD_REQUEST)
        
        otp = random.randint(100000, 999999)

        OTP_STORAGE[email] = {
            "otp":otp,
            "time":time.time()
        }

        send_otp_email(email, otp)
        return Response({"detail":"opt sent to Email"}, status=status.HTTP_200_OK)
    
class ResetPasswordView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = ResetPasswordSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        otp = serializer.validated_data['otp']
        new_password = serializer.validated_data['new_password']

        data = OTP_STORAGE.get(email)
        if not data:
            return Response({"detail":"OTP not found for this email"}, status=status.HTTP_400_BAD_REQUEST)
        
        if data["otp"] != otp:
            return Response({"detail":"Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)
        
        if time.time() - data["time"] > OTP_EXPIRY:
            return Response({"detail":"OTP expired"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"detail":"User not found"}, status=status.HTTP_400_BAD_REQUEST)
        
        user.set_password(new_password)
        user.save()

        del OTP_STORAGE[email]