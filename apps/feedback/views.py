from django.conf import settings
from django.core.mail import send_mail
from django.views.generic import FormView

from .forms import FeedbackForm
from .models import FeedbackMessage


class FeedbackFormView(FormView):
    template_name = "feedback/feedback_form.html"
    form_class = FeedbackForm
    success_url = "/feedback/success/"

    def form_valid(self, form):
        # Сохраняем в БД для истории
        FeedbackMessage.objects.create(
            name=form.cleaned_data["name"],
            email=form.cleaned_data["email"],
            subject=form.cleaned_data["subject"],
            message=form.cleaned_data["message"],
        )
        # Отправляем письмо (в dev — в консоль)
        send_mail(
            subject=f"[Feedback] {form.cleaned_data['subject']}",
            message=(
                f"От: {form.cleaned_data['name']} <{form.cleaned_data['email']}>\n\n"
                f"{form.cleaned_data['message']}"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL
            if hasattr(settings, "DEFAULT_FROM_EMAIL")
            else "noreply@personal_blog.local",
            recipient_list=[settings.ADMINS[0][1]]
            if hasattr(settings, "ADMINS") and settings.ADMINS
            else ["admin@personal_blog.local"],
            fail_silently=False,
        )
        return super().form_valid(form)


class FeedbackSuccessView(FormView):
    """Простая страница успеха после отправки формы."""

    template_name = "feedback/feedback_success.html"
    form_class = FeedbackForm

    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())
