# Problem 2 – Python-Based DevOps Automation

## Overview

This project contains two small Python utilities designed to address everyday DevOps operational tasks: monitoring system resources and checking application availability.

The focus is on simple, reusable automation rather than complex tooling.

## 1. System Health Monitor

A lightweight utility that collects basic system resource information.

**Monitors:**
- CPU utilization
- Memory utilization
- Disk utilization
- Running process count

**Additional functionality:**
- Configurable resource thresholds.
- Warning messages when usage exceeds the defined limits.
- Displays system health information with timestamps.

**Dependency:**

```bash
python -m pip install psutil
```

**Run:**

```bash
python system_monitor.py
```

## 2. Application Health Checker

A simple HTTP-based utility that checks whether an application is reachable.

**Features:**
- Sends HTTP requests to a configured application URL.
- Checks HTTP response status codes.
- Reports application availability as UP or DOWN.
- Handles connection failures and request timeouts.

**Run:**

```bash
python app_health_checker.py
```

Update `APP_URL` in the script to monitor a different application.

## Technologies Used

Python | psutil | urllib | HTTP

## Outcome

Implemented two practical automation scripts that demonstrate basic system monitoring, threshold-based alerts, HTTP health checks, and error handling.

These utilities can serve as a starting point for routine infrastructure and application monitoring tasks.