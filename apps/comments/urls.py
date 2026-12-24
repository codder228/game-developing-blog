from django.urls import path

from .views import CommentCreateView

app_name = "comments"

urlpatterns = [
    path("post/<slug:slug>/add/", CommentCreateView.as_view(), name="comment_add"),
]
