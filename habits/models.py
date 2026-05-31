from django.db import models

from config import settings


class Habit(models.Model):
    """Класс определяющий модель привычки"""

    # LEAD_TIME = [
    #     (15, "15 секунд"),
    #     (30, "30 секунд"),
    #     (60, "1 минуту"),
    #     (90, "1,5 минуты"),
    #     (120, "2 минуты"),
    # ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="users", verbose_name="Пользователь"
    )
    place = models.CharField(max_length=250, help_text="Место выполнения привычки", verbose_name="Место")
    time = models.TimeField(help_text="Время выполнения привычки", verbose_name="Время")
    action = models.CharField(
        max_length=500, help_text="Действие, которое представляет собой привычка", verbose_name="Действие"
    )
    pleasant = models.BooleanField(default=False, verbose_name="Признак приятной привычки")
    related = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, verbose_name="Связанная привычка"
    )
    periodicity = models.PositiveIntegerField(
        default=0, help_text="Периодичность выполнения привычки для напоминания в днях", verbose_name="Периодичность"
    )
    award = models.CharField(
        max_length=500,
        blank=True,
        null=True,
        help_text="Вознаграждение после выполнения привычки",
        verbose_name="Вознаграждение",
    )
    execution_time = models.PositiveIntegerField(
        default=120, help_text="Время на выполнения привычки в секундах", verbose_name="Продолжительность"
    )
    publicity = models.BooleanField(
        default=False, help_text="Публиковать в общий доступ", verbose_name="Признак публичности"
    )
    date = models.DateField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        """Метод определяет строковое представление объекта."""
        return f"{self.action} - {self.time} - {self.place}"

    class Meta:
        """Добавление метаданных к модели Habit."""

        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
        ordering = ["-date"]
        db_table = "habits"
