from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer, LoginSerializer
from django.utils import timezone


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }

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
    permission_classes = [AllowAny]

    def post(self, request):
        print("Login request received with data:", request.data)  # Debug: Log incoming request data

        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            print("Serializer validation failed with errors:", serializer.errors)  # Debug: Log serializer errors
            return Response({"message": "Invalid email or password format"}, status=400)

        print("Serializer validation passed.")  # Debug: Log serializer success

        user = authenticate(
            username=request.data.get("email"),
            password=request.data.get("password")
        )

        if not user:
            print("Authentication failed for email:", request.data.get("email"))
            print("Password provided:", request.data.get("password"))
            return Response({"message": "Invalid credentials"}, status=401)

        print("User authenticated successfully:", user)  # Debug: Log successful authentication

        user.last_login_at = timezone.now()
        user.save()
        print("User last login time updated.")  # Debug: Log last login update

        token = get_tokens_for_user(user)
        print("Tokens generated for user:", token)  # Debug: Log generated tokens

        return Response({
            "token": token,
            "user": user.to_public_json() if user else None
        })


from rest_framework.permissions import IsAuthenticated

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "user": request.user.to_public_json()
        })