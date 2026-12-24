from django.contrib import admin

from .models import Page


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "is_published", "order", "created_at")
    list_filter = ("is_published",)
    search_fields = ("title", "body_markdown")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("body_html", "created_at", "updated_at")
    ordering = ("order", "-created_at")
