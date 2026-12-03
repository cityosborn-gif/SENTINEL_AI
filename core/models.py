
from django.db import models

class SecurityActivity(models.Model):
    ACTIVITY_TYPES = [
        ("password", "Password Check"),
        ("hash", "File Hash"),
        ("headers", "Header Analysis"),
        ("logs", "Log Analysis"),
    ]

    activity_type = models.CharField(
        max_length=20,
        choices=ACTIVITY_TYPES
    )

    summary = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Security activities"

    def __str__(self):
        return f"{self.get_activity_type_display()} - {self.created_at}"