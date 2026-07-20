from django import forms
from .models import UploadedImage


class UploadImageForm(forms.ModelForm):

    class Meta:
        model = UploadedImage
        fields = ["image"]

        widgets = {
            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            )
        }