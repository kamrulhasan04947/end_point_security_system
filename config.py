import os

# Central Console Endpoints
TELEMETRY_URL = "http://localhost:8000/api/agent/telemetry"
UNINSTALL_VERIFY_URL = "http://localhost:8000/api/agent/uninstall/verify"

# Service Configuration
SERVICE_NAME = "PythonEnterpriseSecurityAgent"
SERVICE_DISPLAY_NAME = "Enterprise Security Agent (Python Core)"
SERVICE_DESCRIPTION = "Monitors endpoint processes, ports, browser URLs, and registry changes."