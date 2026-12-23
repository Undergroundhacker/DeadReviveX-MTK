import os
import sys
import subprocess
from PyQt5.QtWidgets import *
from exploits.mtk_brom import enter_brom
from exploits.adb_bypass import start_adb_bypass
from exploits.auth_patch import patch_da_auth

def revive_phone():
    print("[+] Step 1: Checking Device Connection...")
    result = subprocess.getoutput("adb devices")
    if "device" in result:
        print("[+] ADB Mode Detected — Starting Bypass")
        start_adb_bypass()
    elif "unknown" in result:
        print("[+] Unknown Device — Trying MTK BROM Mode")
        enter_brom()
    else:
        print("[!] No Device Found. Check USB Debugging or Cable.")
        return

    print("[+] Step 2: Patching MTK DA Auth...")
    patch_da_auth()

    print("[+] Step 3: Flashing Preloader Patch...")
    os.system("python tools/mtkclient/mtk.py da --preloader payloads/preloader_patch.bin")

    print("[+] Step 4: Revive Complete! Rebooting...")
    os.system("adb reboot")
    QMessageBox.information(None, "Success", "Phone Revived! Lock Removed.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    button = QPushButton("Revive Dead Phone 🔥")
    button.clicked.connect(revive_phone)
    button.show()
    sys.exit(app.exec_())
