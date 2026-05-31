from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from .models import Habit
from .validators import CheckingRelatedHabit, checking_periodicity, checking_time


class HabitSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий представление API при создании и редактировании привычки"""

    class Meta:
        model = Habit
        fields = "__all__"
        validators = [CheckingRelatedHabit("related")]
        extra_kwargs = {
            "execution_time": {"validators": [checking_time]},
            "periodicity": {"validators": [checking_periodicity]},
        }

    def validate(self, data):
        """Исключение одновременного заполнения приятной привычки и вознаграждения"""
        if data.get("related") is not None and data.get("award") is not None:
            raise ValidationError(
                "Не должно быть заполнено одновременно и поле вознаграждения, и поле связанной привычки. "
                "Можно заполнить только одно из двух полей!"
            )
        elif data.get("pleasant") is True and data.get("award") is not None:
            raise ValidationError("У приятной привычки не может быть вознаграждения!")
        elif data.get("pleasant") is True and data.get("related") is not None:
            raise ValidationError("У приятной привычки не может быть связанной привычки!")
        return data


class RetrieveHabitSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий информацию о привычке."""

    class Meta:
        model = Habit
        fields = (
            "action",
            "place",
            "time",
            "pleasant",
            "related",
            "periodicity",
            "award",
            "execution_time",
            "publicity",
        )


class ListHabitsUserSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий информацию о списке привычек пользователя"""

    class Meta:
        model = Habit
        fields = ("action", "place", "time", "pleasant", "periodicity", "execution_time", "publicity")


class ListHabitsSerializer(serializers.ModelSerializer):
    """Сериализатор определяющий информацию о списке общедоступных привычек."""

    class Meta:
        model = Habit
        fields = (
            "action",
            "place",
            "time",
        )
