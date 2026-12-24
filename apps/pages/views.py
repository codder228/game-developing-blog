from django.views.generic import DetailView, ListView

from .models import Page


class PageListView(ListView):
    model = Page
    template_name = "pages/page_list.html"
    context_object_name = "pages"

    def get_queryset(self):
        return Page.objects.filter(is_published=True)


class PageDetailView(DetailView):
    model = Page
    template_name = "pages/page_detail.html"
    context_object_name = "page"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Page.objects.filter(is_published=True)
