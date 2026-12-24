import io

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from PIL import Image

from apps.core.validators import (
    ExtensionBlacklistValidator,
    ImageWhitelistValidator,
)


def make_png(size=10) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (size, size), "red").save(buf, "PNG")
    return buf.getvalue()


class ExtensionBlacklistTest(TestCase):
    def setUp(self):
        self.validator = ExtensionBlacklistValidator([".exe", ".sh", ".svg"])

    def test_blocked_extension_rejected(self):
        f = SimpleUploadedFile("virus.exe", b"MZ\x00\x00")
        with self.assertRaises(ValidationError):
            self.validator(f)

    def test_safe_extension_passes(self):
        f = SimpleUploadedFile("report.pdf", b"%PDF-1.4")
        self.validator(f)  # не должно бросить


class ImageWhitelistTest(TestCase):
    def setUp(self):
        self.validator = ImageWhitelistValidator(2 * 1024 * 1024)

    def test_real_png_passes(self):
        f = SimpleUploadedFile("photo.png", make_png(), content_type="image/png")
        self.validator(f)  # не должно бросить

    def test_real_jpg_passes(self):
        buf = io.BytesIO()
        Image.new("RGB", (10, 10), "blue").save(buf, "JPEG")
        f = SimpleUploadedFile("photo.jpg", buf.getvalue(), content_type="image/jpeg")
        self.validator(f)

    def test_exe_masquerading_as_png_rejected(self):
        f = SimpleUploadedFile("evil.png", b"MZ\x90\x00fake-exe-bytes")
        with self.assertRaises(ValidationError):
            self.validator(f)

    def test_too_large_rejected(self):
        f = SimpleUploadedFile("big.png", b"\x00" * (3 * 1024 * 1024))
        with self.assertRaises(ValidationError):
            self.validator(f)
