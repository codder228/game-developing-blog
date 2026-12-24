from django.contrib import admin

from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("author", "post", "is_published", "created_at")
    list_filter = ("is_published", "created_at")
    search_fields = ("text", "author__email", "post__title")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)
