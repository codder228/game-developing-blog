from django.db import models

from apps.core.models import TimeStampedModel
from apps.core.utils import unique_slug


class Tag(TimeStampedModel):
    name = models.CharField("название", max_length=100, unique=True)
    slug = models.SlugField("slug", max_length=100, unique=True, blank=True)

    class Meta:
        verbose_name = "тег"
        verbose_name_plural = "теги"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(Tag.objects.all(), self.name, instance=self)
        super().save(*args, **kwargs)
