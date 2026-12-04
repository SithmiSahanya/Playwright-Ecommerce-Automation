
import os
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()

TEST_EMAIL = os.getenv("TEST_EMAIL")
TEST_PASSWORD = os.getenv("TEST_PASSWORD")

# Check whether credentials are available
if not TEST_EMAIL or not TEST_PASSWORD:
    raise ValueError("Test credentials are missing from .env file")
