from django.db import models


class Device(models.Model):
    hostname = models.CharField(max_length=120, unique=True)
    last_seen = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.hostname


class WifiSnapshot(models.Model):
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name="snapshots"
    )

    ssid = models.CharField(max_length=120, blank=True)
    bssid = models.CharField(max_length=120, blank=True)
    state = models.CharField(max_length=50, blank=True)
    signal = models.IntegerField(default=0)
    radio_type = models.CharField(max_length=50, blank=True)
    channel = models.CharField(max_length=50, blank=True)
    receive_rate = models.FloatField(default=0)
    transmit_rate = models.FloatField(default=0)
    authentication = models.CharField(max_length=120, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.hostname} - {self.signal}% - {self.created_at}"