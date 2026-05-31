from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Habit
from .permissions import UserInObjPermissions, UserSObjectPermissions
from .serializers import (
    HabitSerializer,
    ListHabitsSerializer,
    ListHabitsUserSerializer,
    RetrieveHabitSerializer,
)


class HabitCreateViewAPI(generics.CreateAPIView):
    """Создание привычка"""

    serializer_class = HabitSerializer

    def perform_create(self, serializer):
        new_lesson = serializer.save()
        new_lesson.user = self.request.user
        new_lesson.save()


class HabitsListUserViewAPI(generics.ListAPIView):
    """Отображение списка привычек Пользователе"""

    serializer_class = ListHabitsUserSerializer
    queryset = Habit.objects.all()

    def get_queryset(self):
        return Habit.objects.filter(author=int(self.request.user.pk))


class HabitRetrieveViewAPI(generics.RetrieveAPIView):
    """Отображение информации об одной привычки."""

    serializer_class = RetrieveHabitSerializer
    queryset = Habit.objects.all()
    permission_classes = [UserInObjPermissions]


class HabitUpdateViewAPI(generics.UpdateAPIView):
    """Редактирование одной привычки"""

    permission_classes = [UserSObjectPermissions]
    serializer_class = HabitSerializer
    queryset = Habit.objects.all()


class HabitDestroyViewAPI(generics.DestroyAPIView):
    """Удаление одной привычки"""

    permission_classes = [UserSObjectPermissions]
    queryset = Habit.objects.all()


class HabitsListViewAPI(generics.ListAPIView):
    """Отображение списка общедоступных привычек"""

    permission_classes = [IsAuthenticated]
    serializer_class = ListHabitsSerializer
    queryset = Habit.objects.filter(publicity=True)
