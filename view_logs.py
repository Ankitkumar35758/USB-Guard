import sqlite3

conn = sqlite3.connect("database/usb_guard.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM usb_logs")

rows = cursor.fetchall()

print("\nUSB LOGS")
print("-" * 70)

for row in rows:
    print(row)

conn.close()