from django.contrib import admin

from .models import Module, UserModule
# Register your models here.

admin.site.register([Module, UserModule])
