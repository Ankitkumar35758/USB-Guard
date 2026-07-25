class RiskEngine:

    def __init__(self):

        self.whitelist = {
            "4C531001430924117473"
        }

        self.blacklist = {
           "4C531001430924117473",
           "USBKILLER001",
           "RUBBERDUCKY001"
           }
    def calculate_risk(self, serial):

     if serial in self.blacklist:
        return "HIGH"

     if serial in self.whitelist:
        return "LOW"

     return "Unknown"