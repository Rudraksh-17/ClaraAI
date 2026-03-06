import json
import os
import sqlite3

base_dir = os.path.dirname(__file__)

demo_path = os.path.join(base_dir, "input", "demo_data.json")
output_path = os.path.join(base_dir, "output", "agent_v1.json")

with open(demo_path, "r") as f:
    demo_data = json.load(f)


# -------------------------
# CREATE AGENT V1
# -------------------------

agent_v1 = {
    "account_id": "account_001",   # added for database tracking
    "version": "v1",
    "source": "demo_call",

    "company_name": demo_data.get("company_name", "unknown"),
    "services_supported": demo_data.get("services", "unknown"),
    "emergency_definition": demo_data.get("emergency_definition", "unknown"),

    "business_hours": "unknown",
    "timezone": "unknown",

    "routing": {
        "emergency_transfer": "unknown"
    },

    "fallback_logic": {
        "transfer_timeout_seconds": "unknown",
        "notify_dispatch": "unknown"
    },

    "integration_constraints": "unknown"
}


os.makedirs(os.path.join(base_dir, "output"), exist_ok=True)

with open(output_path, "w") as f:
    json.dump(agent_v1, f, indent=4)

print("Agent v1 generated.")


# -------------------------
# SQLITE STORAGE
# -------------------------

def store_account_v1(account_data):

    conn = sqlite3.connect("clara_accounts.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO accounts
    (account_id, company_name, business_hours, services_supported, emergency_definition)
    VALUES (?, ?, ?, ?, ?)
    """, (
        account_data.get("account_id"),
        account_data.get("company_name"),
        str(account_data.get("business_hours")),
        str(account_data.get("services_supported")),
        str(account_data.get("emergency_definition"))
    ))

    conn.commit()
    conn.close()


# store v1 data into database
store_account_v1(agent_v1)

print("Account stored in SQLite.")