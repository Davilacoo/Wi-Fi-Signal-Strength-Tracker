# Wi-Fi Signal Strength Tracker

## Description

Wi-Fi Signal Strength Tracker is a Django-based monitoring tool that collects Wi-Fi signal information from Windows devices and displays it in a centralized web dashboard.

The project uses a lightweight Python agent that runs on the monitored machine. The agent executes the Windows command `netsh wlan show interfaces`, parses the output, and sends the collected data to a Django server through an HTTP API.

The dashboard stores historical Wi-Fi measurements and allows the user to analyze how the operating system sees the wireless environment over time.

## Main Objective

The main objective of this project is to monitor Wi-Fi connectivity from the operating system perspective and visualize signal strength changes over time.

## Features

- Collects Wi-Fi information from Windows using `netsh`.
- Sends Wi-Fi data to a Django backend.
- Registers monitored devices automatically.
- Stores historical Wi-Fi snapshots in SQLite.
- Displays the latest Wi-Fi status of each device.
- Shows detailed history for each device.
- Visualizes Wi-Fi signal strength over time using a line chart.
- Computes basic statistics:
  - latest signal
  - average signal
  - minimum signal
  - maximum signal
  - number of measurements

## Architecture

```text
[Windows Device]
      |
      | Python Agent
      | netsh wlan show interfaces
      v
[Django API]
      |
      v
[SQLite Database]
      |
      v
[Web Dashboard]