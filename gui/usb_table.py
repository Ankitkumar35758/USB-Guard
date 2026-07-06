import tkinter as tk
from tkinter import ttk
import sqlite3
import os


class USBTable:

    def clear_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def __init__(self, window):

        self.tree = ttk.Treeview(
            window,
            columns=("Time", "Device", "Risk"),
            show="headings",
            height=15
        )

        self.tree.heading("Time", text="Time")
        self.tree.heading("Device", text="Device")
        self.tree.heading("Risk", text="Risk")

        self.tree.column("Time", width=220)
        self.tree.column("Device", width=420)
        self.tree.column("Risk", width=100)

        self.tree.pack(pady=20)

        self.load_data()

    def load_data(self):

        # Clear old rows before loading new ones
        self.clear_table()

        base_dir = os.path.dirname(os.path.dirname(__file__))
        db_path = os.path.join(base_dir, "database", "usb_guard.db")

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT timestamp, device_name, risk
            FROM usb_logs
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()

        for row in rows:
            self.tree.insert("", tk.END, values=row)

        conn.close()