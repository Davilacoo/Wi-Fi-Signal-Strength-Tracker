from django.contrib import admin
from .models import Device, WifiSnapshot


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("hostname", "last_seen")


@admin.register(WifiSnapshot)
class WifiSnapshotAdmin(admin.ModelAdmin):
    list_display = (
        "device",
        "ssid",
        "signal",
        "radio_type",
        "channel",
        "created_at",
    )

    list_filter = ("ssid", "radio_type", "channel")
    search_fields = ("device__hostname", "ssid", "bssid")