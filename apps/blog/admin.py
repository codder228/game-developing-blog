from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "status", "created_at", "updated_at")
    list_filter = ("status", "author", "created_at")
    search_fields = ("title", "body_markdown")
    readonly_fields = ("slug", "body_html", "created_at", "updated_at")
    autocomplete_fields = ("author",)
    ordering = ("-created_at",)
