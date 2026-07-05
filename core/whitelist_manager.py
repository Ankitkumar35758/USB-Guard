import json
import os


class WhitelistManager:

    def __init__(self):
        self.file = "database/whitelist.json"

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def get_whitelist(self):

        with open(self.file, "r") as f:
            return json.load(f)

    def add_device(self, serial):

        devices = self.get_whitelist()

        if serial not in devices:
            devices.append(serial)

            with open(self.file, "w") as f:
                json.dump(devices, f, indent=4)

    def is_trusted(self, serial):

        return serial in self.get_whitelist()
