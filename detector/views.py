from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .forms import UploadImageForm
from .models import UploadedImage, DetectionResult


@login_required
def upload_image(request):

    if request.method == "POST":

        form = UploadImageForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            upload = form.save(commit=False)
            upload.user = request.user
            upload.save()

            # Temporary result for testing
            result = DetectionResult.objects.create(
                uploaded_image=upload,
                prediction="PENDING",
                ai_confidence=0.0,
                real_confidence=0.0,
                processing_time=0.0,
                model_version="Not analyzed yet"
            )

            return redirect(
                "detection_result",
                result_id=result.id
            )

    else:
        form = UploadImageForm()

    return render(
        request,
        "detector/upload.html",
        {"form": form}
    )


@login_required
def history(request):

    uploads = UploadedImage.objects.filter(
        user=request.user
    ).order_by("-uploaded_at")

    return render(
        request,
        "detector/history.html",
        {"uploads": uploads}
    )


@login_required
def detection_result(request, result_id):

    result = get_object_or_404(
        DetectionResult,
        id=result_id,
        uploaded_image__user=request.user
    )

    return render(
        request,
        "detector/result.html",
        {"result": result}
    )