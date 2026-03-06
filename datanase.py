import sqlite3

conn = sqlite3.connect("clara_accounts.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_id TEXT PRIMARY KEY,
    company_name TEXT,
    business_hours TEXT,
    services_supported TEXT,
    emergency_definition TEXT
)
""")

conn.commit()
conn.close()

print("Database and table created successfully.")