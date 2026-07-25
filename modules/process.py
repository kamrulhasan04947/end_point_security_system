import psutil

def get_running_processes() -> list:
    """Harvests top running processes and memory footprint."""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            pinfo = proc.info
            processes.append({
                "PID": pinfo['pid'],
                "Name": pinfo['name'],
                "MemoryMB": round((pinfo['memory_info'].rss / (1024 * 1024)), 2)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return processes[:50]  # Cap for network payload efficiency