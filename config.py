# config.py
"""
Body for website params and attributes. See main description at the head of custom_pages_generator.py
"""

from datetime import datetime
from pathlib import Path


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
# ── Technical
website_port = 5000
website_nolink_page_address = 'nolink'

start_date = '2026-05-25'
update_date = str(datetime.now())[:10]

languages_dict = {
    'en': 'English',
    'de': 'Deutsch',
    'ru': 'Русский'
}
default_lang_key = 'en'

# ── Paths
root_dir = Path(__file__).parent
locales_dir = root_dir / "locales"
templates_dir = root_dir / "templates"
static_dir = root_dir / "static"
art_dir = root_dir / "articles"
output_dir = root_dir / "docs"

# ── Hero contacts
telegram_user = "@irzinaK"
telegram_link = "https://t.me/irzinaK"

whatsapp_user = "@I_Kiri26"
whatsapp_link = "https://wa.me/qr/NWHD6NTSQ7TCJ1"

linkedin_user = "Irina Kuzmina"
linkedin_link = "https://www.linkedin.com/in/irina-kuzmina-57a317422/?locale=en-US"

github_user = "I-Kiri"
github_link = "https://github.com/I-Kiri"

google_user = "irinekiri@gmail.com"
google_link = "irinekiri@gmail.com"

# ── Hero projects
genialmarx_git_link = "https://github.com/littleteam26/GenialMarx"
marketpulse_git_link = "https://github.com/I-Kiri/Open_MarketPulse"

# ── Special articles slugs
about_dflt_comm_slug = "the-default-committee"
about_dflt_monitor_slug = "default-monitoring-and-recording"


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    pass
