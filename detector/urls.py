from django.urls import path
from . import views

urlpatterns = [

    path(
        "upload/",
        views.upload_image,
        name="upload_image"
    ),

    path(
        "history/",
        views.history,
        name="history"
    ),

    path(
        "result/<int:result_id>/",
        views.detection_result,
        name="detection_result"
    ),

]