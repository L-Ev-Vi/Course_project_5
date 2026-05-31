from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий представление API при создании и редактировании пользователя"""

    class Meta:
        model = User
        fields = "__all__"


class RetrieveUserSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий информацию о пользователе"""

    class Meta:
        model = User
        fields = (
            "id",
            "first_name",
            "last_name",
            "email",
            "tg_chat_id",
            "city",
        )
