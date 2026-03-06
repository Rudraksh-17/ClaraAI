import json
import os
import sqlite3

base_dir = os.path.dirname(__file__)

agent_v1_path = os.path.join(base_dir, "output", "agent_v1.json")
onboarding_path = os.path.join(base_dir, "input", "onboarding_data.json")

agent_v2_path = os.path.join(base_dir, "output", "agent_v2.json")
changelog_path = os.path.join(base_dir, "output", "changelog.json")


# Load files
with open(agent_v1_path, "r") as f:
    agent_v1 = json.load(f)

with open(onboarding_path, "r") as f:
    onboarding_data = json.load(f)


# Create v2
agent_v2 = agent_v1.copy()
agent_v2["version"] = "v2"

updated_fields = []


# Apply onboarding updates
for key, value in onboarding_data.items():

    if key not in agent_v2 or agent_v2[key] != value:
        agent_v2[key] = value
        updated_fields.append(key)


# Save agent_v2.json
with open(agent_v2_path, "w") as f:
    json.dump(agent_v2, f, indent=4)


# Create changelog
changelog = {
    "version_update": "v1 -> v2",
    "updated_fields": updated_fields
}

with open(changelog_path, "w") as f:
    json.dump(changelog, f, indent=4)


print("Agent v2 generated.")


# -------------------------
# SQLITE DATABASE UPDATE
# -------------------------

def update_account_v2(account_data):

    conn = sqlite3.connect("clara_accounts.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE accounts
    SET business_hours = ?, emergency_definition = ?
    WHERE account_id = ?
    """, (
        str(account_data.get("business_hours", "unknown")),
        str(account_data.get("emergency_definition", "unknown")),
        account_data.get("account_id")
    ))

    conn.commit()
    conn.close()


# Call database update
update_account_v2(agent_v2)

print("SQLite database updated.")