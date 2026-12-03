
from django.contrib import admin
from .models import SecurityActivity


@admin.register(SecurityActivity)
class SecurityActivityAdmin(admin.ModelAdmin):
    list_display = (
        "activity_type",
        "summary",
        "created_at",
    )

    list_filter = ("activity_type", "created_at")

    search_fields = ("summary",)

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)
