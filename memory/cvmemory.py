
import sqlite3

DB_PATH = "data/sales_agent.db"

def initialize_memory():

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id TEXT,
            role TEXT,
            message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_message(customer_id, role, message):

    conn = sqlite3.connect(DB_PATH)

    conn.execute(
        """INSERT INTO conversations
        (customer_id, role, message)
        VALUES (?, ?, ?)""",
        (customer_id, role, message)
    )

    conn.commit()
    conn.close()

def get_history(customer_id):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.execute(
        """SELECT role, message FROM conversations
        WHERE customer_id = ?
        ORDER BY id DESC LIMIT 10""",
        (customer_id,)
    )

    rows = cursor.fetchall()
    conn.close()

    rows.reverse()

    return [
        f"{role}: {message}" for role, message in rows
    ]