from django.urls import path

from .apps import HabitsConfig
from .views import (
    HabitCreateViewAPI,
    HabitDestroyViewAPI,
    HabitRetrieveViewAPI,
    HabitsListUserViewAPI,
    HabitsListViewAPI,
    HabitUpdateViewAPI,
)

app_name = HabitsConfig.name

urlpatterns = [
    # User
    path("create/", HabitCreateViewAPI.as_view(), name="habit-create"),
    path("list_habits/", HabitsListUserViewAPI.as_view(), name="habits-list"),
    path("detail/<int:pk>/", HabitRetrieveViewAPI.as_view(), name="habit-detail"),
    path("update/<int:pk>/", HabitUpdateViewAPI.as_view(), name="habit-update"),
    path("delete/<int:pk>/", HabitDestroyViewAPI.as_view(), name="habit-delete"),
    path("habits_publicity/", HabitsListViewAPI.as_view(), name="habits-list-publicity"),
]
