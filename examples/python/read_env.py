import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("EXAMPLE_API_KEY")
if not api_key:
    raise SystemExit("Set EXAMPLE_API_KEY in your local .env file")

print("API key loaded securely (value intentionally not displayed).")
