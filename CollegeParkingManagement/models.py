from db import get_connection

def get_slot(slot_id):
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor(dictionary=True) as cur:
            cur.execute('SELECT * FROM ParkingSlot WHERE id=%s', (slot_id,))
            return cur.fetchone()
    finally:
        conn.close()

def list_slots():
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor(dictionary=True) as cur:
            cur.execute('SELECT * FROM ParkingSlot ORDER BY zone, slot_label')
            return cur.fetchall()
    finally:
        conn.close()

def create_person(name, role, email=None):
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor() as cur:
            cur.execute('INSERT INTO Person (name, role, email) VALUES (%s,%s,%s)', (name, role, email))
            return cur.lastrowid
    finally:
        conn.close()

def create_vehicle(reg_no, owner_id, vtype='car'):
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor() as cur:
            cur.execute('INSERT INTO Vehicle (reg_no, owner_id, type) VALUES (%s,%s,%s)', (reg_no, owner_id, vtype))
            return cur.lastrowid
    finally:
        conn.close()
