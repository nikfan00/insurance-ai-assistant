import sqlite3

def get_connection():
    return sqlite3.connect("insurance.db")


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS claims (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                claim_id TEXT UNIQUE NOT NULL,
                customer TEXT NOT NULL,
                category TEXT NOT NULL,
                damage TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Under review'
            )
        """)

        conn.executemany("""
            INSERT OR IGNORE INTO claims
            (claim_id, customer, category, damage, status)
            VALUES (?, ?, ?, ?, ?)
        """, [
            ("CLAIM-001", "John Pork", "Vehicle insurance", "Brain rot damage", "Under review"),
            ("CLAIM-002", "Ballerina Ebanina", "Home insurance", "Water damage in kitchen", "Approved"),
            ("CLAIM-003", "David Wilson", "Travel insurance", "Flight cancellation", "Rejected")
        ])


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")