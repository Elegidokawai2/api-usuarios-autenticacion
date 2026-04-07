from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema

from .models import User
from .serializers import RegisterSerializer, LoginSerializer, UserProfileSerializer


class RegisterView(APIView):
    """
    POST /api/users/register/

    Registra un nuevo cliente en el sistema.
    Recibe: nombre, email, password, direccion (opcional).
    Retorna: datos del usuario creado y tokens JWT.
    """

    permission_classes = [AllowAny]

    @extend_schema(
        request=RegisterSerializer,
        responses={201: UserProfileSerializer},
        summary="Registrar un nuevo cliente",
        description="Crea una nueva cuenta de usuario y devuelve los datos del usuario junto con tokens JWT.",
    )
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()

            # Generar tokens JWT
            refresh = RefreshToken.for_user(user)

            return Response(
                {
                    "message": "Usuario registrado exitosamente.",
                    "user": UserProfileSerializer(user).data,
                    "tokens": {
                        "refresh": str(refresh),
                        "access": str(refresh.access_token),
                    },
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class LoginView(APIView):
    """
    POST /api/users/login/

    Autentica al usuario y devuelve un token JWT.
    Recibe: email, password.
    Retorna: tokens JWT (access y refresh).
    """

    permission_classes = [AllowAny]

    @extend_schema(
        request=LoginSerializer,
        responses={200: dict},
        summary="Autenticar usuario",
        description="Valida las credenciales del usuario y devuelve tokens JWT de acceso y refresco.",
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = authenticate(
                request,
                email=serializer.validated_data["email"],
                password=serializer.validated_data["password"],
            )
            if user is not None:
                refresh = RefreshToken.for_user(user)
                return Response(
                    {
                        "message": "Inicio de sesión exitoso.",
                        "user": UserProfileSerializer(user).data,
                        "tokens": {
                            "refresh": str(refresh),
                            "access": str(refresh.access_token),
                        },
                    },
                    status=status.HTTP_200_OK,
                )
            return Response(
                {"error": "Credenciales inválidas."},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        return Response(
            {"errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class UserProfileView(APIView):
    """
    GET /api/users/<id>/profile/

    Obtiene los datos del usuario: nombre, correo y dirección de envío.
    Este endpoint es consumido por:
      - Equipo 3 (Pedidos): para validar que el usuario existe.
      - Equipo 5 (Envíos): para obtener la dirección de entrega.
    """

    permission_classes = [AllowAny]

    @extend_schema(
        responses={200: UserProfileSerializer},
        summary="Obtener perfil de usuario",
        description="Devuelve los datos del usuario (nombre, correo, dirección de envío). "
        "Consumido por otros microservicios para validación y logística.",
    )
    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {"error": "Usuario no encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            UserProfileSerializer(user).data,
            status=status.HTTP_200_OK,
        )
