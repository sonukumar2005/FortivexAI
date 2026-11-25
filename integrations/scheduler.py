
import sqlite3

DB_PATH = "data/sales_agent.db"

def book_appointment(customer_id, appointment_time):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id TEXT,
            appointment_time TEXT UNIQUE,
            status TEXT DEFAULT 'Booked'
        )
    """)

    try:
        conn.execute("""
            INSERT INTO appointments
            (customer_id, appointment_time)
            VALUES (?, ?)
        """, (customer_id, appointment_time))

        conn.commit()
        result = "Appointment booked successfully"

    except sqlite3.IntegrityError:
        result = "This appointment slot is already booked"

    conn.close()

    return result