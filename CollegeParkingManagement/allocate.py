from db import get_connection
from datetime import datetime

class AllocationError(Exception):
    pass

def allocate_slot_to_vehicle(slot_id: int, vehicle_id: int):
    conn = get_connection(autocommit=False)
    try:
        cur = conn.cursor()
        try:
            cur.execute('SELECT id, status FROM ParkingSlot WHERE id=%s FOR UPDATE', (slot_id,))
            row = cur.fetchone()
            if not row:
                raise AllocationError('Slot not found')
            if row[1] != 'available':
                raise AllocationError('Slot not available')

            cur.execute('SELECT id FROM Allocation WHERE vehicle_id=%s AND end_time IS NULL FOR UPDATE', (vehicle_id,))
            if cur.fetchone():
                raise AllocationError('Vehicle already has an active allocation')

            cur.execute("UPDATE ParkingSlot SET status='occupied' WHERE id=%s", (slot_id,))
            cur.execute('INSERT INTO Allocation (slot_id, vehicle_id, start_time) VALUES (%s,%s,%s)', (slot_id, vehicle_id, datetime.now()))
            conn.commit()
            return cur.lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            cur.close()
    finally:
        conn.close()

def revoke_allocation(slot_id: int):
    conn = get_connection(autocommit=False)
    try:
        cur = conn.cursor()
        try:
            cur.execute('SELECT id, status FROM ParkingSlot WHERE id=%s FOR UPDATE', (slot_id,))
            row = cur.fetchone()
            if not row:
                raise AllocationError('Slot not found')
            cur.execute('SELECT id FROM Allocation WHERE slot_id=%s AND end_time IS NULL FOR UPDATE', (slot_id,))
            ar = cur.fetchone()
            if not ar:
                raise AllocationError('No active allocation for this slot')
            cur.execute('UPDATE Allocation SET end_time=%s WHERE id=%s', (datetime.now(), ar[0]))
            cur.execute("UPDATE ParkingSlot SET status='available' WHERE id=%s", (slot_id,))
            conn.commit()
            return ar[0]
        except Exception:
            conn.rollback()
            raise
        finally:
            cur.close()
    finally:
        conn.close()
