# config.py
"""
Body for website params and attributes. See main description at the head of custom_pages_generator.py
"""

from datetime import datetime
from pathlib import Path


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
# ── Technical
#website_host = '127.0.0.1'
website_port = 5000
#website_debug = True
website_nolink_page_address = 'nolink'

start_date = '2026-05-25'
update_date = str(datetime.now())[:10]

# ── Paths
root_dir = Path(__file__).parent
templates_dir = root_dir / "templates"
static_dir = root_dir / "static"
art_dir = root_dir / "articles"
output_dir = root_dir / "docs"

# ── Hero data
hero_name = "I-Kiri"
author_first_name = "Irina"
author_surname_name = "Kuzmina"
hero_titles_list = [
    "(Full-Stack) Data Engineer",
    "Analytics Engineer",
    "Technical Business Analyst",
    "Database Developer",
    "Systems Analyst",
    "Android Developer"
]

# ── Hero contacts
telegram_user = "username"
telegram_link = website_nolink_page_address

whatsapp_user = "username"
whatsapp_link = website_nolink_page_address

linkedin_user = "username"
linkedin_link = website_nolink_page_address

github_user = "I-Kiri"
github_link = "https://github.com/I-Kiri"

google_user = "username"
google_link = website_nolink_page_address

# ── Hero projects
genialmarx_git_link = "https://github.com/littleteam26/GenialMarx"
marketpulse_git_link = "https://github.com/I-Kiri/Open_MarketPulse"

# ── Special articles slugs
about_dflt_comm_slug = "committees-struggles"
about_dflt_monitor_slug = "monitory-observation"


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    pass
