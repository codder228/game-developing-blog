from django.contrib import admin

from .models import FeedbackMessage


@admin.register(FeedbackMessage)
class FeedbackMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("subject", "name", "email", "message")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)
    actions = ["mark_as_read"]

    @admin.action(description="Отметить как прочитанное")
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
