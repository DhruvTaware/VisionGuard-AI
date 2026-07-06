from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = (
            "first_name",
            "username",
            "email",
            "password1",
            "password2",
        )

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        placeholders = {
            "first_name": "Enter your full name",
            "username": "Choose a username",
            "email": "Enter your email",
            "password1": "Create password",
            "password2": "Confirm password",
        }

        for field in self.fields:
            self.fields[field].widget.attrs.update({
                "class": "form-control auth-input",
                "placeholder": placeholders.get(field, ""),
            })