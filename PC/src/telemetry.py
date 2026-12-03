import psutil

def get_cpu_usage(interval=1):
    cpu_usage = psutil.cpu_percent(interval=interval)
    return cpu_usage