
import sqlite3

DB_NAME = "jkh.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT,
        password TEXT,
        role TEXT,
        apartment_id INTEGER
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS apartments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apartment_number TEXT,
        owner_name TEXT,
        area REAL,
        residents_count INTEGER,
        personal_account TEXT,
        balance REAL DEFAULT 0
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tariffs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        service_name TEXT,
        price REAL
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS meters(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apartment_id INTEGER,
        service_name TEXT,
        previous_value REAL,
        current_value REAL,
        created_at TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS invoices(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apartment_id INTEGER,
        service_name TEXT,
        consumption REAL,
        tariff REAL,
        total REAL,
        month TEXT,
        status TEXT DEFAULT 'Не оплачено'
    )
    ''')

    cursor.execute(
        "SELECT * FROM users WHERE login='admin'"
    )

    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO users(login,password,role) VALUES(?,?,?)",
            ('admin','admin','admin')
        )

    conn.commit()
    conn.close()
