from django.db import models


class Permission(models.Model):
    scope = models.CharField(max_length=120)
    module_name = models.CharField(max_length=100)
    permissions = models.JSONField([])

    class Meta:
        db_table = 'permissions'