from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import RegisterSerializer, LoginSerializer
from django.utils import timezone


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return str(refresh.access_token)


class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {"message": list(serializer.errors.values())[0][0]},
                status=400
            )

        if User.objects.filter(email=request.data["email"]).exists():
            return Response({"message": "Email already registered"}, status=409)

        if User.objects.filter(username=request.data["username"]).exists():
            return Response({"message": "Username already taken"}, status=409)

        user = serializer.save()
        token = get_tokens_for_user(user)

        return Response({
            "token": token,
            "user": user.to_public_json()
        }, status=201)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response({"message": "Invalid email or password format"}, status=400)

        user = authenticate(
            username=request.data["email"],
            password=request.data["password"]
        )

        if not user:
            return Response({"message": "Invalid credentials"}, status=401)

        user.last_login_at = timezone.now()
        user.save()

        token = get_tokens_for_user(user)

        return Response({
            "token": token,
            "user": user.to_public_json()
        })


from rest_framework.permissions import IsAuthenticated

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "user": request.user.to_public_json()
        })