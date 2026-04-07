from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    """Manager personalizado para el modelo User."""

    def create_user(self, email, nombre, password=None, **extra_fields):
        if not email:
            raise ValueError("El correo electrónico es obligatorio.")
        email = self.normalize_email(email)
        user = self.model(email=email, nombre=nombre, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, nombre, password=None, **extra_fields):
        extra_fields.setdefault("is_admin", True)
        return self.create_user(email, nombre, password, **extra_fields)


class User(AbstractBaseUser):
    """
    Modelo de usuario personalizado para el Identity Service.

    Campos:
        - id: Identificador único (auto-generado).
        - nombre: Nombre completo del usuario.
        - email: Correo electrónico (único, se usa como username).
        - password: Contraseña (heredada de AbstractBaseUser).
        - direccion: Dirección de envío del cliente.
    """

    nombre = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    direccion = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nombre"]

    class Meta:
        db_table = "users"
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return f"{self.nombre} ({self.email})"

    @property
    def is_staff(self):
        return self.is_admin

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return self.is_admin
