

from .deps import os

# ================= OWL OS METADATA =================
PROJECT_NAME = "OSupport"
APP_NAME = "Incident & System Reporting"
VERSION = "v2.0.0"
DEVELOPER = "khaled.s.haddad"
WEBSITE = "owlsec.org"
YEAR = "2026"

# COLORS
PRIMARY = "#00FF00"
ACCENT = "#FF0000"
BG = "#000000"
SIDEBAR_BG = "#0A0A0A"
STATUS_BG = "#111111"
FONT = "Consolas"

# TELEGRAM CONFIG
BOT_TOKEN = os.environ.get("OWL_TG_BOT_TOKEN", "")
CHAT_ID = os.environ.get("OWL_TG_CHAT_ID", "")

# REPORTS THAT WERE NOT SENT
REPORT_DIR = os.path.join(os.path.expanduser("~"), ".local", "share", "osupport")
