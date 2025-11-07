# File: backend/app/core/settings.py

import os
from dotenv import load_dotenv
from pathlib import Path

# --- Load Environment Variables ---
# This line looks for a .env file in the project's root (the 'backend' folder)
# and loads all the variables found in it into the environment.
load_dotenv()

BACKEND_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE_PATH = BACKEND_DIR / ".env"

if not ENV_FILE_PATH.exists():
    print(f"WARNING: .env file not found at {ENV_FILE_PATH}")
else:
    load_dotenv(dotenv_path=ENV_FILE_PATH)
    print(f"--- .env file loaded from {ENV_FILE_PATH} ---")


# --- Google API Key ---
# We fetch the API key from the environment variables.
# If the key is not found, we'll raise an error to stop the app
# because the app is useless without it.
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "Missing environment variable: GOOGLE_API_KEY. "
        "Ensure it is set in the .env file."
    )

print("--- Google API Key successfully loaded from settings. ---")