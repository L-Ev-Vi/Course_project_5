from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .apps import UsersConfig
from .views import UserViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet, basename="users")

app_name = UsersConfig.name

urlpatterns = [
    # User
    path("users/token/", TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name="token_obtain_pair"),
    path("users/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
] + router.urls
