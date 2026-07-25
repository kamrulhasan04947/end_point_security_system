import sys
import subprocess
import requests
import json
import config
from modules.hwid import get_motherboard_serial

def main():
    print("=================================================")
    print("   PYTHON ENTERPRISE AGENT UNINSTALLER")
    print("=================================================")
    
    hwid = get_motherboard_serial()
    print(f"Hardware Identifier (HWID): {hwid}")
    
    token = input("\nEnter Authorization Key from Console: ").strip()
    if not token:
        print("[ERROR] Authorization token required. Aborting.")
        sys.exit(1)

    print("\nVerifying token with Central Console...")
    try:
        response = requests.post(
            config.UNINSTALL_VERIFY_URL,
            json={"hwid": hwid, "token": token},
            timeout=5
        )
        if response.status_code != 200:
            print("[DENIED] Invalid Token or Authorization Failed. Uninstall terminated.")
            sys.exit(1)
    except Exception as e:
        print(f"[ERROR] Could not connect to verification server: {e}")
        sys.exit(1)

    print("[APPROVED] Verification successful. Removing service...")
    execute_service_removal()

def execute_service_removal():
    try:
        # Stop Service via OS Command
        subprocess.run(["sc.exe", "stop", config.SERVICE_NAME], capture_output=True)
        
        # Delete Service Registration
        subprocess.run(["sc.exe", "delete", config.SERVICE_NAME], capture_output=True)

        print("\n[SUCCESS] Python Agent Service successfully stopped and removed.")
    except Exception as e:
        print(f"\n[ERROR] Service removal failure: {e}")

if __name__ == '__main__':
    main()