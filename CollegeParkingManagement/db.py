import mysql.connector
from config import DB_CONFIG

def get_connection(autocommit=False):
    conn = mysql.connector.connect(**DB_CONFIG)
    conn.autocommit = autocommit
    return conn

def fetchall(query, params=None):
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor(dictionary=True) as cur:
            cur.execute(query, params or ())
            return cur.fetchall()
    finally:
        conn.close()

def fetchone(query, params=None):
    conn = get_connection(autocommit=True)
    try:
        with conn.cursor(dictionary=True) as cur:
            cur.execute(query, params or ())
            return cur.fetchone()
    finally:
        conn.close()
