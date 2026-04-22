from django.db import models
from django.core.validators import URLValidator

# Create your models here.

validate_https_or_http = URLValidator(schemes=['http', 'https'])

class Link(models.Model):
    """
    Model representing a shortened URL
    """

    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='links')
    original_url = models.URLField(validators=[validate_https_or_http])
    code = models.CharField(max_length=10, unique=True)
    clicks = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
