import subprocess
import os
import sys

print("Starting Clara AI Pipeline...\n")

base_dir = os.path.dirname(__file__)

try:

    print("Running Agent v1 Builder...")
    subprocess.run(
        [sys.executable, os.path.join(base_dir, "agent_v1.py")],
        check=True
    )

    print("Updating Agent to v2...")
    subprocess.run(
        [sys.executable, os.path.join(base_dir, "agent_v2.py")],
        check=True
    )

    print("Generating Agent Prompt...")
    subprocess.run(
        [sys.executable, os.path.join(base_dir, "prompt_generator.py")],
        check=True
    )

    print("\nPipeline completed successfully!")

except subprocess.CalledProcessError as e:
    print("\nPipeline failed!")
    print("Error:", e)