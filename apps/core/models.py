from django.db import models


class TimeStampedModel(models.Model):
    """Абстрактная модель с датами создания/обновления.
    Наследуй её в blog.Post, comments.Comment и т.д.
    """

    created_at = models.DateTimeField("создан", auto_now_add=True)
    updated_at = models.DateTimeField("обновлён", auto_now=True)

    class Meta:
        abstract = True
