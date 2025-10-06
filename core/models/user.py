from django.db import models

from core.models import Role


# from core.models.base import CommonFields


class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=255)
    scope = models.CharField(max_length=120, default="tenant")
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        db_table = 'users'