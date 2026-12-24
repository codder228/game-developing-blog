from django.db import models

from apps.core.models import TimeStampedModel


class FeedbackMessage(TimeStampedModel):
    """Сохранённое сообщение обратной связи (для истории в админке)."""

    name = models.CharField("имя", max_length=150)
    email = models.EmailField("email")
    subject = models.CharField("тема", max_length=200)
    message = models.TextField("сообщение")
    is_read = models.BooleanField("прочитано", default=False)

    class Meta:
        verbose_name = "сообщение обратной связи"
        verbose_name_plural = "сообщения обратной связи"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} от {self.name} ({self.email})"
