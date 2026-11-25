
import sqlite3

DB_PATH = "data/sales_agent.db"

def save_lead(customer_id, score, status, sentiment):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            customer_id TEXT PRIMARY KEY,
            score INTEGER,
            status TEXT,
            sentiment TEXT
        )
    """)

    conn.execute("""
        INSERT INTO leads
        VALUES (?, ?, ?, ?)
        ON CONFLICT(customer_id) DO UPDATE SET
        score=excluded.score,
        status=excluded.status,
        sentiment=excluded.sentiment
    """, (customer_id, score, status, sentiment))

    conn.commit()
    conn.close()