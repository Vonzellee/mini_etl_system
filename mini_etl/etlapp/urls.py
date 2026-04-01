from django.urls import path
from .views import upload_and_run
from django.views.generic import TemplateView

urlpatterns = [
    path("etl/", upload_and_run, name="etl"),
    path("success/", TemplateView.as_view(template_name="success.html"), name="success"),
]