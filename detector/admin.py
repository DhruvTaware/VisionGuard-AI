from django.contrib import admin
from .models import UploadedImage, DetectionResult


admin.site.register(UploadedImage)
admin.site.register(DetectionResult)