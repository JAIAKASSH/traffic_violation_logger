# 🚦 Smart Traffic Violation Logger

A Flask-based web application developed for digitally managing and tracking traffic violations efficiently. This system helps traffic authorities record violations, generate digital challans with QR codes, and monitor payment status in real time.

---

## 📌 Project Overview

The **Smart Traffic Violation Logger** replaces traditional manual traffic violation record systems with a modern digital solution. Officers can add violations, search vehicle history, update payment status, and generate QR-based challans for quick public access.

---

## ✨ Features

### ✅ Add Violation Record
Traffic officers can log:
- Vehicle Number
- Violation Type
- Location
- Date
- Fine Amount

All records are automatically marked as **Unpaid** initially.

---

### ✅ View Violation History
- Search by vehicle number
- Filter by:
  - Date
  - Violation Type
  - Payment Status

---

### ✅ Update Payment Status
- Change status from:
  - `Unpaid → Paid`

---

### ✅ QR Code Generation
- Generates a unique QR code for every challan
- QR redirects users to a public status page

---

### ✅ Public Status Page
Displays:
- Vehicle Number
- Violation Details
- Fine Amount
- Payment Status

---

### ✅ Responsive User Interface
- Built using Bootstrap
- Clean and user-friendly design

---

# 🛠️ Technologies Used

## Backend
- Python 3.x
- Flask
- SQLAlchemy

## Frontend
- HTML5
- CSS3
- Bootstrap

## Database
- SQLite

## Additional Libraries
- qrcode
- Jinja2

---

# ⚙️ Project Structure

```bash
smart-traffic-violation-logger/
│
├── app.py
├── models.py
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_violation.html
│   ├── history.html
│   ├── challan.html
│   └── status.html
│
├── static/
│
└── instance/
