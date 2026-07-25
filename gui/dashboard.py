import tkinter as tk



from usb_table import USBTable

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import reports
from database import get_statistics

window = tk.Tk()

window.title("USB Guard")
window.geometry("900x800")


title = tk.Label(
    window,
    text="USB Guard Dashboard",
    font=("Arial", 22, "bold")
)
title.pack(pady=10)
stats = get_statistics()


stats_label = tk.Label(
    window,
    text=f"Total Logs: {stats['total']}    LOW: {stats['low']}    HIGH: {stats['high']}    Unknown: {stats['unknown']}",
    font=("Arial", 12, "bold")
)

stats_label.pack(pady=5)

# ---------------- Search Bar ----------------

search_frame = tk.Frame(window)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search:").pack(side=tk.LEFT)

search_entry = tk.Entry(search_frame, width=40)
search_entry.pack(side=tk.LEFT, padx=10)

# Create table
table = USBTable(window)

# Search function
def search():
    
    keyword = search_entry.get().strip()
    

      
    if keyword == "":
        table.load_data()
    else:
        table.search_data(keyword)

# Search button
search_button = tk.Button(
    search_frame,
    text="Search",
    command=search
)
search_button.pack(side=tk.LEFT, padx=5)

# Refresh function
def refresh():
    table.load_data()
    #window.after(2000, refresh)

refresh_button = tk.Button(
    window,
    text="Refresh",
    font=("Arial", 12),
    command=refresh
)
refresh_button.pack(pady=10)

refresh()
# Export CSV Button
csv_button = tk.Button(
    window,
    text="Export CSV",
    font=("Arial", 12),
    command=reports.export_logs
)
csv_button.pack(pady=5)

# Export PDF Button
pdf_button = tk.Button(
    window,
    text="Export PDF",
    font=("Arial", 12),
    command=reports.export_pdf
)
pdf_button.pack(pady=5)

def show_about():
    about = tk.Toplevel(window)
    about.title("About USB Guard")
    about.geometry("420x320")
    about.resizable(False, False)

    tk.Label(
        about,
        text="USB Guard",
        font=("Arial", 20, "bold")
    ).pack(pady=10)

    tk.Label(
        about,
        text="Version 1.0",
        font=("Arial", 12)
    ).pack()

    tk.Label(
        about,
        text="Developer: Ankit Kumar",
        font=("Arial", 12)
    ).pack(pady=5)

    tk.Label(
        about,
        text="Python • Tkinter • SQLite • ReportLab",
        font=("Arial", 11)
    ).pack(pady=10)

    tk.Label(
        about,
        text="USB device monitoring and reporting system.",
        font=("Arial", 11),
        wraplength=350,
        justify="center"
    ).pack(pady=10)

    tk.Button(
        about,
        text="Close",
        width=10,
        command=about.destroy
    ).pack(pady=15)

menu_bar = tk.Menu(window)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)

menu_bar.add_cascade(label="Help", menu=help_menu)

window.config(menu=menu_bar)
window.mainloop()