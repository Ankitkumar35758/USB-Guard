import wmi
import time


class USBMonitor:

    def __init__(self):
        self.wmi = wmi.WMI()
        self.previous_devices = {}

    def get_connected_devices(self):

        devices = {}

        for disk in self.wmi.Win32_DiskDrive():

            if disk.InterfaceType == "USB":

                devices[disk.SerialNumber] = {
                    "name": disk.Caption,
                    "serial": disk.SerialNumber,
                    "device_id": disk.DeviceID
                }

        return devices

    def detect_changes(self):

        current_devices = self.get_connected_devices()

        new_devices = []
        removed_devices = []

        # Detect new USB devices
        for serial in current_devices:
            if serial not in self.previous_devices:
                new_devices.append(current_devices[serial])

        # Detect removed USB devices
        for serial in self.previous_devices:
            if serial not in current_devices:
                removed_devices.append(self.previous_devices[serial])

        self.previous_devices = current_devices

        return new_devices, removed_devices