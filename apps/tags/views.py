from django.views.generic import DetailView, ListView

from .models import Tag


class TagListView(ListView):
    model = Tag
    template_name = "tags/tag_list.html"
    context_object_name = "tags"
    paginate_by = 50


class TagDetailView(DetailView):
    model = Tag
    template_name = "tags/tag_detail.html"
    context_object_name = "tag"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["posts"] = self.object.posts.filter(status="published")
        return ctx
