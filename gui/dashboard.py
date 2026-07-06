import tkinter as tk
from usb_table import USBTable

window = tk.Tk()

window.title("USB Guard")
window.geometry("900x600")

title = tk.Label(
    window,
    text="USB Guard Dashboard",
    font=("Arial", 22, "bold")
)

title.pack(pady=10)

table = USBTable(window)

def refresh():
    table.load_data()
    window.after(2000, refresh)  # Schedule the next refresh after 2 seconds

refresh_button = tk.Button(
    window,
    text="Refresh",
    font=("Arial", 12),
    command=refresh
)

refresh_button.pack(pady=10)

window.mainloop()