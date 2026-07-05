# import sqlite3


# class DatabaseManager:

#     def __init__(self):
#         self.database = "database/usb_guard.db"

#     def create_database(self):
#         conn = sqlite3.connect(self.database)
#         cursor = conn.cursor()

#         cursor.execute("""
#         CREATE TABLE IF NOT EXISTS usb_logs(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             timestamp TEXT,
#             device_name TEXT,
#             serial_number TEXT,
#             action TEXT,
#             risk TEXT
#         )
#         """)

#         conn.commit()
#         conn.close()

#         print("Database Ready!")
import sqlite3


class DatabaseManager:

    def __init__(self):
        self.database = "database/usb_guard.db"

    def create_database(self):
        conn = sqlite3.connect(self.database)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usb_logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            device_name TEXT,
            serial_number TEXT,
            action TEXT,
            risk TEXT
        )
        """)

        conn.commit()
        conn.close()

        print("Database Ready!")

    # ---------- Add this method below ----------
    def save_usb_event(self, timestamp, device_name, serial_number, action, risk):

        conn = sqlite3.connect(self.database)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO usb_logs
        (timestamp, device_name, serial_number, action, risk)
        VALUES (?, ?, ?, ?, ?)
        """, (timestamp, device_name, serial_number, action, risk))

        conn.commit()
        conn.close()