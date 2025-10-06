from django.db import models

from core.models.base import CommonFields


class Role(CommonFields):
    scope = models.CharField(max_length=120, default="tenant")
    name = models.CharField(max_length=100)
    description = models.TextField()
    has_full_access = models.BooleanField(default=False)
    permissions = models.JSONField([])

    class Meta:
        db_table = 'roles'