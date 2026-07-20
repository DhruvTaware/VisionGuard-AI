from django.db import models
from django.contrib.auth.models import User


class UploadedImage(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to="uploads/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} - {self.id}"

class UploadedImage(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to="uploads/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.id}"


class DetectionResult(models.Model):

    PREDICTION_CHOICES = [
        ("REAL", "Real Image"),
        ("AI", "AI Generated"),
        ("PENDING", "Pending"),
    ]

    uploaded_image = models.OneToOneField(
        UploadedImage,
        on_delete=models.CASCADE,
        related_name="detection_result"
    )

    prediction = models.CharField(
        max_length=20,
        choices=PREDICTION_CHOICES,
        default="PENDING"
    )

    ai_confidence = models.FloatField(
        default=0.0
    )

    real_confidence = models.FloatField(
        default=0.0
    )

    heatmap_image = models.ImageField(
        upload_to="heatmaps/",
        blank=True,
        null=True
    )

    localized_image = models.ImageField(
        upload_to="results/",
        blank=True,
        null=True
    )

    processing_time = models.FloatField(
        blank=True,
        null=True
    )

    model_version = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Result {self.id} - {self.prediction}"