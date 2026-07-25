import uiautomation as auto
import psutil

def get_active_browser_urls() -> list:
    """Uses UI Automation to retrieve address bar URLs from Edge and Chrome."""
    results = []
    target_browsers = ["chrome.exe", "msedge.exe"]
    
    for proc in psutil.process_iter(['name']):
        try:
            pname = proc.info['name'].lower()
            if pname in target_browsers:
                window = auto.WindowControl(searchDepth=1, ClassName='Chrome_WidgetWin_1')
                if window.Exists(maxSearchSeconds=1):
                    edit = window.EditControl(searchDepth=10)
                    if edit.Exists(maxSearchSeconds=1):
                        url = edit.GetValuePattern().Value
                        if url and ("http" in url or "." in url):
                            results.append({"Browser": pname, "URL": url})
        except Exception:
            continue
            
    return results