import wmi

def get_motherboard_serial() -> str:
    """Extracts the Motherboard Serial Number using Windows WMI interface."""
    try:
        c = wmi.WMI()
        for board in c.Win32_BaseBoard():
            if board.SerialNumber:
                return str(board.SerialNumber).strip()
    except Exception:
        pass
    return "HWID-UNKNOWN-MOTHERBOARD"