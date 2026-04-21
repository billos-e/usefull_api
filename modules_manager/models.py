from django.db import models
from django.contrib.auth.models import User

# from api.models import User

# Create your models here.

class Module(models.Model):

    name = models.CharField(max_length=30)
    description = models.CharField(max_length=150)

    users = models.ManyToManyField(
        User,
        through="UserModule",
        related_name="user_module"
    )

class UserModule(models.Model):

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, # related_name=
    )
    module = models.ForeignKey(
        Module, on_delete=models.CASCADE, # related_name=
    )
    active = models.BooleanField(default=True)