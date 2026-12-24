from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel
from apps.core.validators import comment_image_validators


class Comment(TimeStampedModel):
    post = models.ForeignKey(
        "blog.Post",
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="пост",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="автор",
    )
    text = models.TextField("текст", max_length=1000)
    image = models.ImageField(
        "картинка",
        upload_to="comments/images/",
        blank=True,
        validators=comment_image_validators(),
    )
    is_published = models.BooleanField("опубликован", default=True)

    class Meta:
        verbose_name = "комментарий"
        verbose_name_plural = "комментарии"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Комментарий {self.author.email} к «{self.post.title}»"
