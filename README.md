# 🛡️ USB Guard

A Python-based cybersecurity application that monitors USB device activity, records connection and removal events, classifies device risk, and generates security reports through a desktop dashboard.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 Overview

USB Guard is a Windows desktop application developed in Python for monitoring USB device activity. The application detects USB insertion and removal events, stores them in an SQLite database, classifies the device risk level, and provides a graphical dashboard to search logs, view statistics, and export reports in CSV and PDF formats.

This project demonstrates cybersecurity concepts such as endpoint monitoring, event logging, risk analysis, and report generation.

---

# ✨ Features

- 🔍 Detect USB device insertion and removal
- 📊 Desktop dashboard built with Tkinter
- 📈 USB activity statistics
- 🔎 Search USB logs
- ⚠️ Risk classification (LOW / HIGH / Unknown)
- 💾 SQLite database storage
- 📄 Export reports to PDF
- 📁 Export logs to CSV
- 🖥️ Simple and user-friendly interface

---
# ⚙️ How It Works

1. The application continuously monitors USB device activity.
2. When a USB device is connected or removed, the event is detected.
3. Device information is stored in an SQLite database.
4. A risk level is assigned based on predefined rules.
5. Users can view logs in the dashboard, search records, and export reports in CSV or PDF format.
---

# 🛠️ Technologies Used

- Python 3
- Tkinter
- SQLite
- WMI (Windows Management Instrumentation)
- ReportLab
- CSV
- Git
- GitHub

---

# 📂 Project Structure

```text
USB_Guard/
│
├── assets/
├── core/
│   ├── database_manager.py
│   ├── risk_engine.py
│   ├── usb_monitor.py
│   └── whitelist_manager.py
├── database/
│   └── usb_guard.db
├── docs/
├── gui/
│   ├── dashboard.py
│   └── usb_table.py
├── logs/
├── screenshots/
├── alerts.py
├── config.py
├── database.py
├── main.py
├── reports.py
├── requirements.txt
└── README.md
```
---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/Ankitkumar35758/USB-Guard.git
```

## Open the Project Folder

```bash
cd USB-Guard
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Dashboard

```bash
python gui/dashboard.py
```

---
# 📷 Screenshots

## Dashboard

![Dashboard](screenshots/dashboard.png)

## PDF Report

![PDF Report](screenshots/pdf_reports.png)

## About Window

![About Window](screenshots/about.png)
```

## PDF Report

> Add a screenshot of the generated PDF report.

```text
screenshots/pdf_report.png
```

## About Window

> Add a screenshot of the About window.

```text
screenshots/about.png
```

---

# 🎯 Future Improvements

- Email alerts for HIGH-risk USB devices
- Device blacklist management
- USB device blocking
- Cloud synchronization
- Multi-user authentication
- Automatic scheduled reports

---

# 👨‍💻 Developer

**Ankit Kumar**

Computer Science Student

Cybersecurity Enthusiast

GitHub:
https://github.com/Ankitkumar35758

---

# 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.