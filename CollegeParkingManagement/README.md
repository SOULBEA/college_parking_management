# College Vehicle & Parking Slot Management System (Python + MySQL)

## Overview
This project is a practical implementation of a campus **Parking Management System** built using **Python (Tkinter GUI)** and **MySQL**.  
It allows you to register students/faculty vehicles, allocate or revoke parking slots, and visualize the parking layout.

---

## Features
- Register Students/Faculty and their Vehicles
- Allocate or Revoke Parking Slots with Transaction Control
- Prevent Double Booking using `SELECT ... FOR UPDATE`
- View Parking Layout in a Tkinter GUI (color-coded slots)
- Admin CLI for manual control

---

## Project Structure
```
CollegeParkingManagement/
│
├── admin.py          # CLI tool for admin operations
├── allocate.py       # Allocation logic (transaction-based)
├── config.py         # MySQL configuration
├── db.py             # Database connection helpers
├── gui.py            # Tkinter visual interface
├── models.py         # Data access functions (DAO)
├── schema.sql        # SQL script to create tables and insert sample slots
└── requirements.txt  # Dependencies list
```

---

## Prerequisites
- Python 3.10 or later
- MySQL Server (InnoDB enabled)
- `mysql-connector-python` package

---

## Installation & Setup

### 1. Create Database
Run `schema.sql` in MySQL Workbench or CLI:
```sql
SOURCE path_to_project/schema.sql;
```

### 2. Configure Database
Edit `config.py` and update credentials:
```python
DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'your_user',
    'password': 'your_password',
    'database': 'college_parking',
    'port': 3306
}
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Admin CLI
Register persons, vehicles, and allocate/revoke slots:
```bash
python admin.py
```

### 5. Run GUI
Visual view of parking slots (green = available, yellow = reserved, red = occupied):
```bash
python gui.py
```

---

## Notes
- Uses transactions with `SELECT FOR UPDATE` to ensure safe concurrent slot allocation.
- All foreign key relationships (Person → Vehicle → Allocation → ParkingSlot) are enforced in MySQL.
- Extendable to REST APIs (Flask/FastAPI) or hardware integration (RFID/barcode scanning).

---

## Author
Created by **Animesh Sharma** (B.Tech CSE Project)
