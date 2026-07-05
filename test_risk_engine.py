from core.risk_engine import RiskEngine

risk = RiskEngine()

print("Trusted Device :", risk.calculate_risk("4C531001430924117473"))
print("Unknown Device :", risk.calculate_risk("ABC123456"))