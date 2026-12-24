from django.db import connection, models
from django.test import TransactionTestCase

from apps.core.utils import transliterate_slug, unique_slug


class TempSlugModel(models.Model):
    slug = models.SlugField(max_length=50, unique=True)

    class Meta:
        app_label = "core"


def _set_fk(enabled: bool):
    """SQLite-прагма: PRAGMA foreign_keys = ON/OFF."""
    with connection.cursor() as cur:
        cur.execute(f"PRAGMA foreign_keys = {'ON' if enabled else 'OFF'}")


class SlugTest(TransactionTestCase):
    """TransactionTestCase: TestCase оборачивает setUpClass в atomic,
    а SQLite schema_editor требует отключённых FK-проверок ДО транзакции."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        _set_fk(False)
        try:
            with connection.schema_editor() as se:
                se.create_model(TempSlugModel)
        finally:
            _set_fk(True)

    @classmethod
    def tearDownClass(cls):
        _set_fk(False)
        try:
            with connection.schema_editor() as se:
                se.delete_model(TempSlugModel)
        finally:
            _set_fk(True)
        super().tearDownClass()

    def test_cyrillic_transliteration(self):
        self.assertEqual(transliterate_slug("Привет мир"), "privet-mir")

    def test_unique_slug_on_collision(self):
        qs = TempSlugModel.objects.all()
        self.assertEqual(unique_slug(qs, "Привет мир"), "privet-mir")
        TempSlugModel.objects.create(slug="privet-mir")
        self.assertEqual(unique_slug(qs, "Привет мир"), "privet-mir-2")
