from django.urls import path

from .views import FeedbackFormView, FeedbackSuccessView

app_name = "feedback"

urlpatterns = [
    path("", FeedbackFormView.as_view(), name="feedback_form"),
    path("success/", FeedbackSuccessView.as_view(), name="feedback_success"),
]
