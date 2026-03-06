import json
import os
import sqlite3


def get_account_data(account_id):

    conn = sqlite3.connect("clara_accounts.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT company_name, business_hours, emergency_definition FROM accounts WHERE account_id=?",
        (account_id,)
    )

    data = cursor.fetchone()

    conn.close()

    return data


base_dir = os.path.dirname(__file__)

agent_v2_path = os.path.join(base_dir, "output", "agent_v2.json")
prompt_path = os.path.join(base_dir, "output", "agent_prompt.txt")


# Load agent JSON (to get account_id safely)
with open(agent_v2_path, "r") as f:
    agent = json.load(f)

account_id = agent.get("account_id", "account_001")


# Try reading from database
db_data = get_account_data(account_id)

if db_data:
    company, business_hours, emergency_definition = db_data
else:
    # fallback if DB empty
    company = agent.get("company_name", "the company")
    business_hours = agent.get("business_hours", "unknown")
    emergency_definition = agent.get("emergency_definition", "unknown")


prompt = f"""
You are Clara, the AI receptionist for {company}.

Business Hours: {business_hours}

Emergency situations include:
{emergency_definition}


BUSINESS HOURS FLOW

1. Greeting
Thank the caller for calling {company}.

2. Ask Purpose
Ask the caller the reason for their call.

3. Collect Information
Collect the caller's name and phone number.

4. Transfer or Route
If the issue is an emergency, transfer the call to dispatch.

5. Fallback
If the transfer fails, notify dispatch.

6. Ask if anything else is needed.

7. Close the call politely.


AFTER HOURS FLOW

1. Greeting
Inform the caller the office is closed.

2. Ask Purpose
Ask how you can assist.

3. Confirm Emergency
Ask if the situation is an emergency.

4. If Emergency
Immediately collect:
- Name
- Phone number
- Address

5. Attempt transfer to dispatch.

6. If transfer fails
Apologize and assure follow-up.

7. If Non-Emergency
Collect request details and confirm follow-up during business hours.

8. Ask if anything else is needed.

9. Close call.
"""


with open(prompt_path, "w") as f:
    f.write(prompt)

print("Prompt generated successfully.")