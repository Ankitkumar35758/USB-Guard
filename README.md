# 🛡️ USB Guard

A Python-based USB Monitoring and Endpoint Security Tool for Windows.

---

## 📌 Overview

USB Guard monitors USB devices connected to a Windows computer in real time.

It detects USB insertion and removal events, logs them into an SQLite database, checks whether the device is trusted using a whitelist, and assigns a risk level.

This project is designed to demonstrate cybersecurity concepts such as endpoint monitoring, event logging, and risk analysis.

---

## ✨ Features

- ✅ Real-time USB monitoring
- ✅ USB insertion & removal detection
- ✅ SQLite database logging
- ✅ Trusted USB whitelist
- ✅ Risk classification (LOW / HIGH)
- ✅ Object-Oriented Programming (OOP)
- ✅ Modular project structure

---

## 🛠️ Technologies Used

- Python 3
- SQLite
- WMI (Windows Management Instrumentation)
- Git & GitHub

---

## 📂 Project Structure

```
USB-Guard/
│
├── core/
│   ├── database_manager.py
│   ├── usb_monitor.py
│   ├── whitelist_manager.py
│   └── risk_engine.py
│
├── database/
│
├── logs/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### Clone the repository

```bash
git clone https://github.com/Ankitkumar35758/USB-Guard.git
```

### Go to project folder

```bash
cd USB-Guard
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## 🔮 Future Improvements

- GUI Dashboard
- Windows Notifications
- CSV Export
- PDF Report
- SHA-256 File Hashing
- Device Blocking
- Statistics Dashboard

---

## 👨‍💻 Author

Ankit Kumar

GitHub:
https://github.com/Ankitkumar35758