from prometheus_client import start_http_server, Gauge
import psutil
import time
import socket

# Create metrics
cpu_usage = Gauge('system_cpu_usage', 'CPU Usage Percentage')
memory_usage = Gauge('system_memory_usage', 'Memory Usage Percentage')
disk_usage = Gauge('system_disk_usage', 'Disk Usage Percentage')

# Start Prometheus metrics server
start_http_server(8000)

hostname = socket.gethostname()

print(f"Monitoring started on {hostname} at port 8000")

while True:
    # Collect system metrics
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    # Update metrics
    cpu_usage.set(cpu)
    memory_usage.set(memory)
    disk_usage.set(disk)

    print(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

    time.sleep(5)