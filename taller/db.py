import mysql.connector
from django.conf import settings

def get_conn():
    cfg = settings.MYSQL_CONFIG
    return mysql.connector.connect(**cfg)

def query(sql, params=None, fetch='all'):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute(sql, params or ())
    rows = None
    if fetch == 'one':
        rows = cur.fetchone()
    elif fetch == 'all':
        rows = cur.fetchall()
    else:
        rows = None
    cur.close()
    conn.close()
    return rows

def execute(sql, params=None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(sql, params or ())
    conn.commit()
    cur.close()
    conn.close()

def execute_returning_id(sql, params=None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(sql, params or ())
    last_id = cur.lastrowid
    conn.commit()
    cur.close()
    conn.close()
    return last_id
