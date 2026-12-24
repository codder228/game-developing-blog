from django.conf import settings
from django.db import models
from django.urls import reverse

from apps.core.markdown import render_markdown
from apps.core.models import TimeStampedModel
from apps.core.utils import unique_slug
from apps.core.validators import post_file_validators, post_image_validators


class Post(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", "Черновик"
        PUBLISHED = "published", "Опубликован"

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="автор",
    )
    title = models.CharField("заголовок", max_length=200)
    slug = models.SlugField("slug", max_length=255, unique=True, blank=True)
    image = models.ImageField(
        "обложка",
        upload_to="posts/images/",
        blank=True,
        validators=post_image_validators(),
    )
    file = models.FileField(
        "файл",
        upload_to="posts/files/",
        blank=True,
        validators=post_file_validators(),
    )
    body_markdown = models.TextField("текст (Markdown)")
    body_html = models.TextField("текст (HTML)", blank=True, editable=False)
    status = models.CharField(
        "статус",
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    tags = models.ManyToManyField(
        "tags.Tag",
        related_name="posts",
        blank=True,
        verbose_name="теги",
    )

    class Meta:
        verbose_name = "пост"
        verbose_name_plural = "посты"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blog:post_detail", kwargs={"slug": self.slug})

    def save(self, *args, **kwargs):
        self.body_html = render_markdown(self.body_markdown)
        if not self.slug:
            self.slug = unique_slug(Post.objects.all(), self.title, instance=self)
        super().save(*args, **kwargs)
