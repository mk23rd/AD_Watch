from django.db import models


class SecurityPlaceholder(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        verbose_name = "Security Placeholder"
        verbose_name_plural = "Security Placeholder"
