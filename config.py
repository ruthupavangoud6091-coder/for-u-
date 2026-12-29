
import os
from dotenv import load_dotenv

load_dotenv()

# =====================================
# NAYOA 2.0 PREMIUM - MAIN CONFIGURATION
# =====================================

# Bot Identity
BOT_NAME = "Nayoa 2.0 Premium"
VERSION = "2.0.0"
PREFIX = "$"

# Discord Token
TOKEN = os.getenv("DISCORD_TOKEN")

# Owner Information
OWNER_ID = 1504060916575113307

# Database
DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    "database/kyoka.db"
)

# Environment
ENVIRONMENT = os.getenv("ENVIRONMENT", "production")

# Feature Settings
PREMIUM_ENABLED = True
AI_ENABLED = True
MUSIC_ENABLED = True
ECONOMY_ENABLED = True
SHOP_ENABLED = True
TICKETS_ENABLED = True
GAMES_ENABLED = True
MODERATION_ENABLED = True

# Bot Status
STATUS_TEXT = "Nayoa 2.0 Premium | $help"

# Owner Check
def is_owner(user_id: int) -> bool:
    return user_id == OWNER_ID

# Token Validation
if not TOKEN:
    raise RuntimeError(
        "DISCORD_TOKEN is missing. Add your bot token to the .env file."
    )

