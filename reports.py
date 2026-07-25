import sqlite3
import csv
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

DATABASE = "database/usb_guard.db"
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle
)

from reportlab.lib import colors
DATABASE = "database/usb_guard.db"

def export_logs():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT timestamp, device_name, serial_number, action, risk
        FROM usb_logs
    """)

    rows = cursor.fetchall()

    with open("usb_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Device Name",
            "Serial Number",
            "Action",
            "Risk"
        ])

        writer.writerows(rows)

    conn.close()

    print("✅ Report exported successfully as usb_report.csv")

def export_pdf():

    status_conn = sqlite3.connect(DATABASE)
    cursor = status_conn.cursor()

    cursor.execute("""
        SELECT timestamp, device_name, serial_number, action, risk
        FROM usb_logs
    """)

    rows = cursor.fetchall()
    status_conn.close()

    data = [
        ["Timestamp", "Device", "Serial", "Action", "Risk"]
    ]

    for row in rows:
        data.append(list(row))

    pdf = SimpleDocTemplate("USB_Guard_Report.pdf")

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))
    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph("<b><font size=18>USB Guard Security Report</font></b>", styles["Title"])
    elements.append(title)

    elements.append(Spacer(1, 15))

    date = Paragraph(
    f"<b>Generated On:</b> {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
    styles["Normal"]
    )
    elements.append(date)

    elements.append(Spacer(1, 15))

    cursor = sqlite3.connect(DATABASE).cursor()

    cursor.execute("SELECT COUNT(*) FROM usb_logs")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='LOW'")
    low = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='HIGH'")
    high = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM usb_logs WHERE risk='Unknown'")
    unknown = cursor.fetchone()[0]

    stats = Paragraph(
    f"""
    <b>Statistics</b><br/><br/>
    Total Logs : {total}<br/>
    LOW : {low}<br/>
    HIGH : {high}<br/>
    Unknown : {unknown}
    """,
    styles["Normal"]
    )

    elements.append(stats)

    elements.append(Spacer(1, 20))

    elements.append(table)
    pdf.build(elements)

    print("✅ PDF exported successfully as USB_Guard_Report.pdf")