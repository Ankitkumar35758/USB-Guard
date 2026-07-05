from core.whitelist_manager import WhitelistManager


class RiskEngine:

    def __init__(self):
        self.whitelist = WhitelistManager()

    def calculate_risk(self, serial):

        if self.whitelist.is_trusted(serial):
            return "LOW"

        return "HIGH"