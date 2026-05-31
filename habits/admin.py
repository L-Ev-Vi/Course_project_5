from django.contrib import admin

from .models import Habit


@admin.register(Habit)
class HabitOfServiceAdmin(admin.ModelAdmin):
    """Класс регистрации и настройки отображения модели 'Habit' в админке"""

    list_display = (
        "pk",
        "user",
        "action",
        "place",
        "time",
        "periodicity",
        "execution_time",
        "pleasant",
        "publicity",
    )
    search_fields = ("action",)
    list_filter = ("user", "periodicity", "execution_time", "pleasant", "publicity")
