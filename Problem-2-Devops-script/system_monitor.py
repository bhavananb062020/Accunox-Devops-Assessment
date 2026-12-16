
import psutil
import time
from datetime import datetime
from pathlib import Path

# Alert thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 85


def monitor_system():
    print("=" * 45)
    print("       SYSTEM HEALTH MONITOR")
    print("=" * 45)

    # CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory usage
    memory = psutil.virtual_memory()
    memory_usage = memory.percent

    # Disk usage
    disk = psutil.disk_usage(Path.home().anchor)
    disk_usage = disk.percent

    # Running process count
    process_count = len(psutil.pids())

    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print(f"CPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage: {disk_usage}%")
    print(f"Running Processes: {process_count}")

    print("\nHealth Status:")

    if cpu_usage > CPU_THRESHOLD:
        print("WARNING: High CPU usage!")
    else:
        print("CPU: Normal")

    if memory_usage > MEMORY_THRESHOLD:
        print("WARNING: High memory usage!")
    else:
        print("Memory: Normal")

    if disk_usage > DISK_THRESHOLD:
        print("WARNING: High disk usage!")
    else:
        print("Disk: Normal")

    print("=" * 45)


if __name__ == "__main__":
    monitor_system()
