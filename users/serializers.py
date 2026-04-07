from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer para el registro de nuevos usuarios."""

    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "nombre", "email", "password", "direccion"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    """Serializer para la autenticación de usuarios."""

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer para el perfil del usuario (solo lectura)."""

    class Meta:
        model = User
        fields = ["id", "nombre", "email", "direccion"]
        read_only_fields = fields
