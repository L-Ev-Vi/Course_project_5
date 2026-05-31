from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import User
from .permissions import UserIsObjPermissions
from .serializers import RetrieveUserSerializer, UserSerializer

# Users


class UserViewSet(viewsets.ModelViewSet):
    """Класс описывающий логику обработки HTTP запросов"""

    queryset = User.objects.all()

    def get_serializer_class(self):
        if self.action == "retrieve":
            if self.request.user == self.get_object():
                return UserSerializer
            return RetrieveUserSerializer
        return UserSerializer

    def get_permissions(self):
        """Создает экземпляр и возвращает список разрешений, необходимых для этого представления."""
        if self.action == "create":
            permission_classes = [AllowAny]
        elif self.action in ("retrieve", "update", "partial_update", "destroy"):
            permission_classes = [IsAuthenticated, UserIsObjPermissions]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        new_user = serializer.save(is_active=True)
        new_user.set_password(new_user.password)
        new_user.save()
