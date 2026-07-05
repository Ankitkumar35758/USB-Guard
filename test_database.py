from database import save_usb_event
from datetime import datetime

save_usb_event(
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "SanDisk Cruzer Blade",
    "4C531001430924117473",
    "Connected",
    "Unknown"
)

print("USB event saved successfully!")
