from rest_framework.permissions import BasePermission


class UserInObjPermissions(BasePermission):
    """Проверка, что объект принадлежит пользователю или, что объект общедоступен."""

    def has_object_permission(self, request, view, obj):
        if obj.user == request.user or obj.publicity == True:
            return True
        return False


class UserSObjectPermissions(BasePermission):
    """Проверка принадлежности объекта пользователю."""

    def has_object_permission(self, request, view, obj):
        if obj.user == request.user:
            return True
        return False
