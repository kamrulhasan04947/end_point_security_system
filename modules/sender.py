import requests
import json
import config

def send_telemetry(hwid: str, hostname: str, event_type: str, payload: dict) -> bool:
    """Sends JSON telemetry envelopes to the Laravel Central Dashboard."""
    body = {
        "hwid": hwid,
        "hostname": hostname,
        "event_type": event_type,
        "payload": payload
    }
    
    try:
        response = requests.post(
            config.TELEMETRY_URL,
            data=json.dumps(body),
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        return response.status_code == 200
    except Exception:
        return False