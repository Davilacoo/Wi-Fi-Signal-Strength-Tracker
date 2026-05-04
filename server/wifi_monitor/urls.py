from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("devices/<int:device_id>/", views.device_detail, name="device_detail"),
    path("api/wifi/report/", views.report_wifi, name="report_wifi"),
]