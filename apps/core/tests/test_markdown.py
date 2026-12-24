from django.test import TestCase

from apps.core.markdown import render_markdown


class RenderMarkdownTest(TestCase):
    def test_renders_headings_code_lists(self):
        md = "# Заголовок\n\n- пункт 1\n- пункт 2\n\n```python\nprint(1)\n```"
        html = render_markdown(md)
        self.assertIn("<h1>Заголовок</h1>", html)
        self.assertIn("<ul>", html)
        self.assertIn("<li>пункт 1</li>", html)
        self.assertIn("<code", html)

    def test_strips_script_tag(self):
        html = render_markdown("Привет <script>alert('xss')</script> мир")
        self.assertNotIn("<script", html)
        self.assertNotIn("alert", html)

    def test_strips_javascript_links(self):
        html = render_markdown("[клик](javascript:alert(1))")
        self.assertNotIn("javascript:", html)

    def test_strips_event_handlers(self):
        html = render_markdown('<p onclick="evil()">текст</p>')
        self.assertNotIn("onclick", html)

    def test_allows_safe_link(self):
        html = render_markdown("[сайт](https://example.com)")
        self.assertIn('href="https://example.com"', html)
