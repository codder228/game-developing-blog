from django import forms


class FeedbackForm(forms.Form):
    name = forms.CharField(
        label="Ваше имя",
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "Иван Иванов"}),
    )
    email = forms.EmailField(
        label="Ваш email",
        widget=forms.EmailInput(attrs={"placeholder": "example@mail.com"}),
    )
    subject = forms.CharField(
        label="Тема",
        max_length=200,
        widget=forms.TextInput(attrs={"placeholder": "Вопрос по статье..."}),
    )
    message = forms.CharField(
        label="Сообщение",
        widget=forms.Textarea(attrs={"rows": 6, "placeholder": "Ваше сообщение..."}),
    )
