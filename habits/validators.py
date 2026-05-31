from rest_framework.validators import ValidationError

from .models import Habit


class CheckingRelatedHabit:
    """Проверка, что связанная привычка не имеет признака приятной привычки"""

    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        habit_id = dict(value).get(self.field)
        if habit_id:
            habit = Habit.objects.get(pk=habit_id)
            if habit.pleasant:
                raise ValidationError(
                    "В связанные привычки могут попадать только " "привычки с признаком приятной привычки!"
                )


def checking_time(time):
    """Проверка, что указанное время не превышает 120 секунд"""
    if time > 120:
        raise ValidationError("Время выполнения привычки не должно превышать 2-х минут!")
    return time


def checking_periodicity(periodicity):
    """Проверка, что указанное время не превышает 120 секунд"""
    if periodicity > 6:
        raise ValidationError("Нельзя выполнять привычку реже, чем 1 раз в 7 дней!")
    return periodicity
