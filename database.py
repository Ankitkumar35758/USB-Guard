import sqlite3

# # print("SQLite imported successfully!")
# import sqlite3

# # Connect to the database
# conn = sqlite3.connect("database/usb_guard.db")

# # Create a cursor
# cursor = conn.cursor()

# # Create the table if it doesn't already exist
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS usb_logs (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     timestamp TEXT,
#     device_name TEXT,
#     serial_number TEXT,
#     action TEXT,
#     risk TEXT
# )
# """)

# # Save changes
# conn.commit()

# # Close the database
# conn.close()

# print("Database and table created successfully!")import sqlite3

DATABASE = "database/usb_guard.db"

def create_database():
    conn = sqlite3.connect(DATABASE)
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


def save_usb_event(timestamp, device_name, serial_number, action, risk):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO usb_logs(timestamp, device_name, serial_number, action, risk)
    VALUES (?, ?, ?, ?, ?)
    """, (timestamp, device_name, serial_number, action, risk))

    conn.commit()
    conn.close()


def get_statistics():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM usb_logs")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='LOW'")
    low = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='HIGH'")
    high = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='Unknown'")
    unknown = cursor.fetchone()[0]

    conn.close()

    print("Statistics:")
    print(total, low, high, unknown)

    return {
        "total": total,
        "low": low,
        "high": high,
        "unknown": unknown
    }


if __name__ == "__main__":
    create_database()
    print("Database ready!")