"""Валидаторы загружаемых файлов для постов и комментариев.

Каждый класс имеет deconstruct() — иначе Django не может записать
validators=[...] в файл миграции (ValueError: Cannot serialize).
"""

from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError


class FileSizeValidator:
    def __init__(self, max_bytes: int):
        self.max_bytes = max_bytes

    def __call__(self, value):
        if value.size and value.size > self.max_bytes:
            raise ValidationError(
                "Файл %(size)s МБ превышает лимит %(limit)s МБ.",
                params={
                    "size": round(value.size / 1024 / 1024, 2),
                    "limit": round(self.max_bytes / 1024 / 1024, 2),
                },
                code="file_too_large",
            )

    def deconstruct(self):
        path = f"{self.__class__.__module__}.{self.__class__.__qualname__}"
        return path, (self.max_bytes,), {}


class ExtensionBlacklistValidator:
    def __init__(self, blocked_extensions):
        self.blocked_extensions = [e.lower() for e in blocked_extensions]
        self.blocked = set(self.blocked_extensions)

    def __call__(self, value):
        ext = Path(value.name).suffix.lower()
        if ext in self.blocked:
            raise ValidationError(
                "Файлы с расширением «%(ext)s» запрещены.",
                params={"ext": ext},
                code="extension_blocked",
            )

    def deconstruct(self):
        path = f"{self.__class__.__module__}.{self.__class__.__qualname__}"
        return path, (self.blocked_extensions,), {}


class ImageWhitelistValidator:
    ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
    ALLOWED_PIL_FORMATS = {"JPEG", "PNG"}

    def __init__(self, max_bytes: int):
        self.max_bytes = max_bytes

    def __call__(self, value):
        ext = Path(value.name).suffix.lower()
        if ext not in self.ALLOWED_EXTENSIONS:
            raise ValidationError(
                "Разрешены только изображения jpg/jpeg/png. Получено: «%(ext)s».",
                params={"ext": ext},
                code="extension_not_allowed",
            )
        value.seek(0)
        try:
            img = Image.open(value)
            img.verify()
        except (UnidentifiedImageError, OSError):
            raise ValidationError(
                "Файл повреждён или не является изображением.",
                code="invalid_image",
            )
        finally:
            value.seek(0)
        if img.format not in self.ALLOWED_PIL_FORMATS:
            raise ValidationError(
                "Настоящий формат файла «%(fmt)s» не в списке разрешённых.",
                params={"fmt": img.format},
                code="mime_not_allowed",
            )
        FileSizeValidator(self.max_bytes)(value)

    def deconstruct(self):
        path = f"{self.__class__.__module__}.{self.__class__.__qualname__}"
        return path, (self.max_bytes,), {}


def post_file_validators():
    return [
        FileSizeValidator(settings.POST_FILE_MAX_SIZE),
        ExtensionBlacklistValidator(settings.BLOCKED_UPLOAD_EXTENSIONS),
    ]


def post_image_validators():
    return [
        FileSizeValidator(settings.POST_IMAGE_MAX_SIZE),
        ExtensionBlacklistValidator(settings.BLOCKED_UPLOAD_EXTENSIONS),
    ]


def comment_image_validators():
    return [ImageWhitelistValidator(settings.COMMENT_IMAGE_MAX_SIZE)]
