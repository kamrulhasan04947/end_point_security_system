import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import time
import socket
import config

from modules.hwid import get_motherboard_serial
from modules.network import get_active_listening_ports
from modules.process import get_running_processes
from modules.browser import get_active_browser_urls
from modules.registry import RegistryWatcher
from modules.sender import send_telemetry

class PythonEndpointAgentService(win32serviceutil.ServiceFramework):
    _svc_name_ = config.SERVICE_NAME
    _svc_display_name_ = config.SERVICE_DISPLAY_NAME
    _svc_description_ = config.SERVICE_DESCRIPTION

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        self.is_running = True
        self.hwid = get_motherboard_serial()
        self.hostname = socket.gethostname()

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)
        self.is_running = False

    def SvcDoRun(self):
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,
            (self._svc_name_, '')
        )
        self.main()

    def main(self):
        # Start Registry Watcher in a background thread
        def on_install_detected(message):
            send_telemetry(self.hwid, self.hostname, "app_install", {"message": message})

        reg_watcher = RegistryWatcher(callback=on_install_detected)
        reg_watcher.start()

        # Primary Telemetry Harvesting Loop
        while self.is_running:
            try:
                # 1. Harvest & Send Listening Ports
                ports = get_active_listening_ports()
                send_telemetry(self.hwid, self.hostname, "ports", ports)

                # 2. Harvest & Send Running Processes
                processes = get_running_processes()
                send_telemetry(self.hwid, self.hostname, "processes", processes)

                # 3. Harvest & Send Active Browser URLs
                urls = get_active_browser_urls()
                if urls:
                    send_telemetry(self.hwid, self.hostname, "browser_urls", urls)

            except Exception as e:
                pass

            # Wait 30 seconds or until service stop event triggers
            rc = win32event.WaitForSingleObject(self.hWaitStop, 30000)
            if rc == win32event.WAIT_OBJECT_0:
                break

if __name__ == '__main__':
    win32serviceutil.HandleCommandLine(PythonEndpointAgentService)