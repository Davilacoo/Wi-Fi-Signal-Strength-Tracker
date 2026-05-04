from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
import json


from .models import Device, WifiSnapshot


def clean_percent(value):
    """
    Converts values like '84%' into integer 84.
    If conversion fails, returns 0.
    """
    try:
        return int(str(value).replace("%", "").strip())
    except ValueError:
        return 0


def clean_float(value):
    """
    Converts values like '144.4' or '144,4' into float 144.4.
    If conversion fails, returns 0.0.
    """
    try:
        return float(str(value).replace(",", ".").strip())
    except ValueError:
        return 0.0


@csrf_exempt
def report_wifi(request):
    """
    Receives Wi-Fi data from the Python agent and stores it as a snapshot.
    """

    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    hostname = data.get("hostname", "unknown-device")

    device, _ = Device.objects.get_or_create(hostname=hostname)
    device.last_seen = timezone.now()
    device.save()

    snapshot = WifiSnapshot.objects.create(
        device=device,
        ssid=data.get("ssid", ""),
        bssid=data.get("bssid", ""),
        state=data.get("state", ""),
        signal=clean_percent(data.get("signal", "0")),
        radio_type=data.get("radio_type", ""),
        channel=data.get("channel", ""),
        receive_rate=clean_float(data.get("receive_rate", "0")),
        transmit_rate=clean_float(data.get("transmit_rate", "0")),
        authentication=data.get("authentication", ""),
    )

    return JsonResponse({
        "status": "ok",
        "device": device.hostname,
        "snapshot_id": snapshot.id,
        "signal": snapshot.signal
    })


def dashboard(request):
    devices = Device.objects.all().order_by("hostname")
    latest_data = []

    for device in devices:
        latest_snapshot = device.snapshots.order_by("-created_at").first()

        latest_data.append({
            "device": device,
            "snapshot": latest_snapshot
        })

    return render(request, "wifi_monitor/dashboard.html", {
        "latest_data": latest_data
    })

def device_detail(request, device_id):
    device = get_object_or_404(Device, id=device_id)
    snapshots = list(device.snapshots.order_by("created_at"))

    last_20_snapshots = snapshots[-20:]

    signals = [snapshot.signal for snapshot in last_20_snapshots]
    labels = [snapshot.created_at.strftime("%H:%M:%S") for snapshot in last_20_snapshots]

    latest_signal = signals[-1] if signals else None
    average_signal = round(sum(signals) / len(signals), 2) if signals else None
    min_signal = min(signals) if signals else None
    max_signal = max(signals) if signals else None

    return render(request, "wifi_monitor/device_detail.html", {
        "device": device,
        "snapshots": reversed(last_20_snapshots),

        "chart_labels_json": json.dumps(labels),
        "chart_signals_json": json.dumps(signals),

        "latest_signal": latest_signal,
        "average_signal": average_signal,
        "min_signal": min_signal,
        "max_signal": max_signal,
        "measurement_count": len(signals),
    })

    return render(request, "wifi_monitor/device_detail.html", {
        "device": device,
        "snapshots": snapshots
    })