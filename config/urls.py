from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from apps.core.views import HomeView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("blog/", include("apps.blog.urls")),
    path("tags/", include("apps.tags.urls")),
    path("comments/", include("apps.comments.urls")),
    path("pages/", include("apps.pages.urls")),
    path("feedback/", include("apps.feedback.urls")),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
