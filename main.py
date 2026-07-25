from core.database_manager import DatabaseManager
from core.usb_monitor import USBMonitor
from core.risk_engine import RiskEngine

from tkinter import messagebox
import tkinter as tk

from datetime import datetime
import time

# Initialize modules
db = DatabaseManager()
db.create_database()

usb = USBMonitor()
risk_engine = RiskEngine()

root = tk.Tk()
root.withdraw()   # Hide the main window
print("=" * 50)
print("USB Guard Started")
print("Waiting for USB events...")
print("=" * 50)

while True:

    new_devices, removed_devices = usb.detect_changes()

    # New USB connected
    for device in new_devices:

        risk = risk_engine.calculate_risk(device["serial"])

        if risk == "HIGH":
         messagebox.showwarning(
        "USB Guard Alert",
        f"⚠ HIGH RISK USB DETECTED!\n\n"
        f"Device : {device['name']}\n"
        f"Serial : {device['serial']}\n"
        f"Risk   : {risk}"
        )

        print("\n" + "=" * 50)
        print("USB CONNECTED")
        print("=" * 50)
        print(f"Device : {device['name']}")
        print(f"Serial : {device['serial']}")
        print(f"Risk   : {risk}")

        db.save_usb_event(
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            device["name"],
            device["serial"],
            "Connected",
            risk
        )

    # USB removed
    for device in removed_devices:

        print("\n" + "=" * 50)
        print("USB REMOVED")
        print("=" * 50)
        print(f"Device : {device['name']}")

        db.save_usb_event(
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            device["name"],
            device["serial"],
            "Removed",
            "N/A"
        )

    time.sleep(2)