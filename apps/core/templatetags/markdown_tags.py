from django import template

from apps.core.markdown import render_markdown

register = template.Library()


@register.filter(name="markdown")
def markdown_filter(value):
    """Шаблонный фильтр: {{ text|markdown }} → HTML."""
    return render_markdown(value)
