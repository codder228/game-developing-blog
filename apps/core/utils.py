"""Slug-утилиты: транслитерация кириллицы + уникальность."""

from django.http import FileResponse
from slugify import slugify


def transliterate_slug(value: str, max_length: int = 255) -> str:
    """'Привет мир' → 'privet-mir'. Если пусто — fallback 'item'."""
    return slugify(value, allow_unicode=False)[:max_length] or "item"


def unique_slug(
    queryset, value: str, field: str = "slug", instance=None, max_length: int = 255
) -> str:
    """Генерирует уникальный slug: при коллизии добавляет -2, -3, ..."""
    base = transliterate_slug(value, max_length)
    candidate = base
    counter = 1

    qs = queryset
    if instance is not None and instance.pk is not None:
        qs = qs.exclude(pk=instance.pk)

    while qs.filter(**{field: candidate}).exists():
        counter += 1
        suffix = f"-{counter}"
        candidate = base[: max_length - len(suffix)] + suffix

    return candidate


def file_as_download(field_file, filename: str | None = None) -> FileResponse:
    """Отдача вложения строго как скачивание (не отображение в браузере)."""
    return FileResponse(
        field_file.open("rb"),
        as_attachment=True,
        filename=filename or field_file.name.rsplit("/", 1)[-1],
    )
