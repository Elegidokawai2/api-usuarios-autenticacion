from django.urls import path
from .views import RegisterView, LoginView, UserProfileView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="user-register"),
    path("login/", LoginView.as_view(), name="user-login"),
    path("<int:user_id>/profile/", UserProfileView.as_view(), name="user-profile"),
]
