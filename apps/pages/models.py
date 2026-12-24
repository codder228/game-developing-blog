from django.db import models
from django.urls import reverse

from apps.core.markdown import render_markdown
from apps.core.models import TimeStampedModel
from apps.core.utils import unique_slug


class Page(TimeStampedModel):
    title = models.CharField("заголовок", max_length=200)
    slug = models.SlugField("slug", max_length=255, unique=True, blank=True)
    body_markdown = models.TextField("текст (Markdown)")
    body_html = models.TextField("текст (HTML)", blank=True, editable=False)
    is_published = models.BooleanField("опубликована", default=True)
    order = models.PositiveIntegerField(
        "порядок", default=0, help_text="Меньше — выше в списке"
    )

    class Meta:
        verbose_name = "страница"
        verbose_name_plural = "страницы"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("pages:page_detail", kwargs={"slug": self.slug})

    def save(self, *args, **kwargs):
        self.body_html = render_markdown(self.body_markdown)
        if not self.slug:
            self.slug = unique_slug(Page.objects.all(), self.title, instance=self)
        super().save(*args, **kwargs)
