import psutil

def get_active_listening_ports() -> list:
    """Harvests active listening TCP ports on the system."""
    listening_ports = []
    try:
        connections = psutil.net_connections(kind='tcp')
        for conn in connections:
            if conn.status == psutil.CONN_LISTEN:
                listening_ports.append({
                    "Port": conn.laddr.port,
                    "Address": conn.laddr.ip
                })
    except Exception:
        pass
    return listening_ports