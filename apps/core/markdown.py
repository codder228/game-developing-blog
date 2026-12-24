"""Markdown → HTML с санитизацией bleach.

Разрешаем: заголовки, абзацы, списки, цитаты, код, ссылки (http/https/mailto),
изображения, таблицы, hr, базовое inline-форматирование.
Вырезаем: script, iframe, style, обработчики событий, javascript-ссылки.
"""

import re

import bleach
import markdown

# Блоки script/style вырезаем вместе с содержимым (bleach оставил бы текст внутри)
_SCRIPT_STYLE_RE = re.compile(
    r"<(script|style)\b[^>]*>.*?</\1>",
    re.IGNORECASE | re.DOTALL,
)

ALLOWED_TAGS = [
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "p",
    "br",
    "hr",
    "ul",
    "ol",
    "li",
    "blockquote",
    "pre",
    "code",
    "a",
    "img",
    "table",
    "thead",
    "tbody",
    "tr",
    "th",
    "td",
    "strong",
    "em",
    "del",
    "sup",
    "sub",
]

ALLOWED_ATTRIBUTES = {
    "a": ["href", "title"],
    "img": ["src", "alt", "title"],
    "code": ["class"],
    "pre": ["class"],
    "th": ["colspan", "rowspan"],
    "td": ["colspan", "rowspan"],
    "ol": ["start"],
}

ALLOWED_PROTOCOLS = ["http", "https", "mailto"]

MD_EXTENSIONS = ["extra", "nl2br", "sane_lists"]


def render_markdown(text: str) -> str:
    """Markdown → чистый безопасный HTML."""
    if not text:
        return ""
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    html = _SCRIPT_STYLE_RE.sub("", html)
    return bleach.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols=ALLOWED_PROTOCOLS,
        strip=True,
    )
