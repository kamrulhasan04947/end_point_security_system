import threading
import wmi

class RegistryWatcher(threading.Thread):
    """Listens for software installation events via WMI Registry Notification."""
    def __init__(self, callback):
        super().__init__(daemon=True)
        self.callback = callback

    def run(self):
        try:
            c = wmi.WMI()
            watcher = c.watch_for(
                raw_wql="SELECT * FROM RegistryKeyChangeEvent WHERE Hive='HKEY_LOCAL_MACHINE' AND KeyPath='SOFTWARE\\\\Microsoft\\\\Windows\\\\CurrentVersion\\\\Uninstall'"
            )
            while True:
                event = watcher()
                if event and self.callback:
                    self.callback("System Registry installation change detected in 64-bit hive.")
        except Exception:
            pass