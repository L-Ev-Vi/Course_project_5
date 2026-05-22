from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Класс определяющий модель пользователя"""

    username = None

    email = models.EmailField(unique=True, verbose_name="Адрес электронной почты")
    tg_chat_id = models.CharField(max_length=50, verbose_name="Телеграм chat-id", help_text="Укажите телеграм chat-id")
    city = models.CharField(max_length=100, blank=True, null=True, verbose_name="Город")

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        """Метод определяет строковое представление объекта."""
        return f"{self.first_name} {self.last_name}"

    class Meta:
        """Добавление метаданных к модели User."""

        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["-date_joined"]
        db_table = "users"
