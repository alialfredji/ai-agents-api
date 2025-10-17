import contextlib
import os

from dotenv import load_dotenv

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

with contextlib.suppress(FileNotFoundError):
    load_dotenv(".env")

###############################################################################
# Load environment variables as global
# -----------------------------------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
