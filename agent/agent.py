import argparse
import json
import socket
import subprocess
import time
from datetime import datetime, timezone

import requests


SERVER_URL = "http://127.0.0.1:8000/api/wifi/report/"


def parse_netsh_output(output):
    data = {}

    for line in output.splitlines():
        line = line.strip()

        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip().lower()
            value = value.strip()

            data[key] = value

    return data


def get_value(data, *possible_keys, default="Unknown"):
    for key in possible_keys:
        if key.lower() in data:
            return data[key.lower()]

    return default


def get_wifi_info():
    command = ["netsh", "wlan", "show", "interfaces"]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    raw_data = parse_netsh_output(result.stdout)

    return {
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat(),

        "ssid": get_value(raw_data, "ssid"),
        "bssid": get_value(raw_data, "bssid"),

        "state": get_value(raw_data, "state", "estado"),
        "signal": get_value(raw_data, "signal", "señal"),
        "radio_type": get_value(raw_data, "radio type", "tipo de radio"),
        "channel": get_value(raw_data, "channel", "canal"),

        "receive_rate": get_value(
            raw_data,
            "receive rate (mbps)",
            "velocidad de recepción (mbps)"
        ),

        "transmit_rate": get_value(
            raw_data,
            "transmit rate (mbps)",
            "velocidad de transmisión (mbps)"
        ),

        "authentication": get_value(
            raw_data,
            "authentication",
            "autenticación"
        ),
    }


def send_report():
    payload = get_wifi_info()

    response = requests.post(
        SERVER_URL,
        json=payload,
        timeout=10
    )

    print("Payload sent:")
    print(json.dumps(payload, indent=2, ensure_ascii=False))

    print("\nServer response:")
    print(response.status_code)
    print(response.text)
    print("-" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Wi-Fi Signal Strength Tracker Agent"
    )

    parser.add_argument(
        "--watch",
        action="store_true",
        help="Run continuously and send Wi-Fi snapshots periodically"
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=30,
        help="Interval between reports in seconds"
    )

    args = parser.parse_args()

    if args.watch:
        print(f"Wi-Fi agent started. Sending data every {args.interval} seconds.")
        print("Press CTRL+C to stop.")
        print("-" * 60)

        while True:
            try:
                send_report()
            except KeyboardInterrupt:
                print("\nAgent stopped by user.")
                break
            except Exception as error:
                print("Error while sending report:", error)
                print("-" * 60)

            time.sleep(args.interval)
    else:
        send_report()


if __name__ == "__main__":
    main()