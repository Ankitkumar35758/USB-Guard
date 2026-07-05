from core.whitelist_manager import WhitelistManager

wm = WhitelistManager()

# Add your SanDisk USB serial number
wm.add_device("4C531001430924117473")

# Check whether it is trusted
if wm.is_trusted("4C531001430924117473"):
    print("✅ Device is Trusted")
else:
    print("❌ Device is NOT Trusted")