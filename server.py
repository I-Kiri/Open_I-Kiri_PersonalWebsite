# server.py
"""
I-Kiri's Personal Website v0.0.2 (by kuzminais, 20260531)
------------------------------------
A Flask‑based personal website with a blog and a clean and modern CSS dark theme responsive to different devices. All articles are written in Markdown and converted to HTML. The website tracks unique article reads, user sessions, and page visits using in‑memory counters persisted to a JSON file.

USAGE (run and keep running):
    python server.py

NOTES:
  - this version is for Flask debug mode only

TODO:
    + add logger
    + README - requirements from requirements.txt, not hardcode
    + README - secret block -> env through getenv
    + delete sql blocks
    + demo video project presentation

    - translation into three languages (flask-babel OR babel lib OR language/de_DE.json, config.py). See info at
        https://codingeasypeasy.com/blog/flask-i18n-implementing-internationalization-in-python-web-applications/
        https://phrase.com/blog/posts/flask-app-tutorial-i18n/

    + hero stack style
    + hero stack content
    + blog page responsive (not ready for phones and other devices)
    - bettering blog page responsive
    + links management
    - link creation
    - article creation
    - logger into json_analytics.py
    - choose final monitoring option (current SQL is slow, JSON isn't persistent enough)
    - deployment version (no app.run, INFO at werkzeug of the logger.py )
"""

import os
from re import sub
from unicodedata import normalize
from random import choices
from string import ascii_letters
from pathlib import Path

from flask import Flask, render_template, abort, session, request
from markdown import markdown
from dotenv import load_dotenv

from monitoring.json_analytics import init_json_file, load_data_from_json, save_single_var
from monitoring.logger import create_logger


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
from config import (
    # tech params
    website_host,
    website_port,
    website_debug,

    start_date,
    update_date,
    logging_start_datetime,

    logging_dir,

    # articles dir
    art_dir,

    # hero info
    hero_name,
    author_first_name,
    author_surname_name,
    hero_titles_list,

    # contact info
    telegram_user, telegram_link,

    whatsapp_user, whatsapp_link,

    linkedin_user, linkedin_link,

    github_user, github_link,

    google_user, google_link,

    # projects info
    genialmarx_git_link,

    marketpulse_git_link,

    # articles info
    about_dflt_comm_slug,
    about_dflt_monitor_slug,

)


# ── JSON ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
# create json storage if doesn't exist
init_json_file()
# load data from json
json_data = load_data_from_json()


# ── Backend ───────────────────────────────────────────────────────────────────────────────────────────────────────────
# unique users
users_s = json_data["users_s"]
# visits per view
view_visits_d = json_data["view_visits_d"]
# users visits per view
users_view_visits_d = json_data["users_view_visits_d"]
# user visits per article
users_articles_visits_d = json_data["users_articles_visits_d"]
# unique reads per article
articles_unique_reads_d = json_data["articles_unique_reads_d"]


# writing my own slugify
def slugify(
        i: str
) -> str:
    """Own slugify that passes empty spaces normally"""
    value = normalize('NFKD', i).encode('ascii', 'ignore').decode('ascii')  # to ASCII and lowercase
    value = sub(r'[^\w\s-]', '', value).strip().lower()  # non-letters/numbers/spaces
    return sub(r'[-\s]+', '-', value)    # spaces/hyphens sequences with a single hyphen


# loading articles
blog_articles_list = []
for i, file in enumerate(art_dir.glob("*.md")):

    art_id = i
    art_name = file.name[9:].replace(".md", "")
    art_date = file.name[:4] + "-" + file.name[4:6] + "-" + file.name[6:8]
    art_slug = slugify(art_name)
    art_full_path = file.absolute()

    article = {"id" : art_id, "name" : art_name, "date" : art_date, "slug" : art_slug, "path" : art_full_path}
    blog_articles_list.append(article)

    # putting all articles into dictionary for unique reads count
    if art_slug not in articles_unique_reads_d:
        articles_unique_reads_d[art_slug] = 0

# create logger
website_logger, website_logger_path = create_logger(logging_time=logging_start_datetime, logging_dir=logging_dir)


# ── SiteMain ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def site_main():
    """Main"""
    website_logger.info(f"Website logging started at {logging_start_datetime}.")
    website_logger.info(f"See log at {website_logger_path} when website is down.")

    app = Flask(
        __name__,
        static_folder='static',
        template_folder='templates',
    )
    # loading .env data from .env file and getting secret key from there
    load_dotenv()
    app.secret_key = os.getenv("WEBSITE_SECRET_KEY")


    @app.context_processor
    def inject_request():
        """Requests for navbar undeline in templates"""
        try:
            return {'request': request}
        except Exception as e:
            website_logger.error(f"PAGE ABORTED: 'inject_request' caused an unexpected error: {e}", exc_info=True)
            abort(404)


    @app.route('/') # '/' because it's a start page
    def home():
        """Start page, 'home'"""
        try:
            template = "home.html"
            view_name = "home"

            # user register and save
            if 'visitor_id' not in session:
                session['visitor_id'] = ''.join(choices(ascii_letters, k=64))
            visitor_id = session['visitor_id']

            users_s.add(visitor_id)

            # visits per view counter
            view_visits_d[view_name] = view_visits_d.get(view_name, 0) + 1

            # user visits per view
            user_visits = users_view_visits_d[visitor_id] = users_view_visits_d.get(visitor_id, dict())
            user_visits[view_name] = user_visits.get(view_name, 0) + 1

            # debug prints
            #print('users_s:', users_s)
            #print('view_visits_d:', view_visits_d)
            #print('users_view_visits_d:', users_view_visits_d)

            # sending monitoring raw data
            #insert_user_if_new(visitor_id)
            #increment_view_visits(view_name)
            #increment_user_view_visits(visitor_id, view_name)

            # sending monitoring into json
            save_single_var("users_s", users_s)
            save_single_var("view_visits_d", view_visits_d)
            save_single_var("users_view_visits_d", users_view_visits_d)

            # getting hero titles
            home_hero_titles_list = ",".join(hero_titles_list)

            # rendering
            result = render_template(
                template,
                start_date=start_date,
                update_date=update_date,

                hero_name=hero_name,
                hero_titles=home_hero_titles_list
            )

            return result
        except Exception as e:
            website_logger.error(f"PAGE ABORTED: 'Home' page caused an unexpected error: {e}", exc_info=True)
            abort(404)


    @app.route('/about')
    def about():
        """'About' page"""
        try:
            template = "about.html"
            view_name = "about"

            # user register and save
            if 'visitor_id' not in session:
                session['visitor_id'] = ''.join(choices(ascii_letters, k=64))
            visitor_id = session['visitor_id']

            users_s.add(visitor_id)

            # visits per view counter
            view_visits_d[view_name] = view_visits_d.get(view_name, 0) + 1

            # user visits per view
            user_visits = users_view_visits_d[visitor_id] = users_view_visits_d.get(visitor_id, dict())
            user_visits[view_name] = user_visits.get(view_name, 0) + 1

            # debug prints
            #print('users_s:', users_s)
            #print('view_visits_d:', view_visits_d)
            #print('users_view_visits_d:', users_view_visits_d)

            # sending monitoring raw data
            #insert_user_if_new(visitor_id)
            #increment_view_visits(view_name)
            #increment_user_view_visits(visitor_id, view_name)

            # sending monitoring into json
            save_single_var("users_s", users_s)
            save_single_var("view_visits_d", view_visits_d)
            save_single_var("users_view_visits_d", users_view_visits_d)

            # rendering
            result = render_template(
                template,
                start_date=start_date,
                update_date=update_date,

                hero_name=hero_name,
                author_name=author_first_name + ' ' + author_surname_name,

                # user links
                username_telegram=telegram_user,
                link_telegram=telegram_link,

                username_whatsapp=whatsapp_user,
                link_whatsapp=whatsapp_link,

                username_linkedin=linkedin_user,
                link_linkedin=linkedin_link,

                username_github=github_user,
                link_github=github_link,

                username_googlemail=google_user,
                link_googlemail=google_link,

                # project links
                genialmarx_github=genialmarx_git_link,

                marketpulse_github=marketpulse_git_link,

                # articles links
                about_dflt_comm_slug=about_dflt_comm_slug,
                about_dflt_monitor_slug=about_dflt_monitor_slug
            )

            return result
        except Exception as e:
            website_logger.error(f"PAGE ABORTED: 'About' page caused an unexpected error: {e}", exc_info=True)
            abort(404)


    @app.route('/blog')
    @app.route('/blog/<slug>')
    def blog(slug=None):
        """'Blog' page"""
        try:
            template = "blog.html"
            view_name = "blog"

            # user register and save
            if 'visitor_id' not in session:
                session['visitor_id'] = ''.join(choices(ascii_letters, k=64))
            visitor_id = session['visitor_id']

            users_s.add(visitor_id)

            # visits per view counter
            view_visits_d[view_name] = view_visits_d.get(view_name, 0) + 1

            # user visits per view
            user_visits = users_view_visits_d[visitor_id] = users_view_visits_d.get(visitor_id, dict())
            user_visits[view_name] = user_visits.get(view_name, 0) + 1

            # debug prints
            #print('users_s:', users_s)
            #print('view_visits_d:', view_visits_d)

            # sending monitoring raw data
            #insert_user_if_new(visitor_id)
            #increment_view_visits(view_name)
            #increment_user_view_visits(visitor_id, view_name)

            # sending monitoring into json
            save_single_var("users_s", users_s)
            save_single_var("view_visits_d", view_visits_d)
            save_single_var("users_view_visits_d", users_view_visits_d)

        # finding selected article if exists
            selected_dict = None
            if slug:
                selected_dict = next(
                    (row for row in blog_articles_list if row['slug'] == slug),
                    None
                )
            else:   # default - the newest article by id
                if blog_articles_list:
                    selected_dict = max(blog_articles_list, key=lambda i: i['id'])

            # finding content by article_id
            content = None
            if selected_dict:
                content = markdown(
                    Path(selected_dict["path"]).read_text(encoding="utf-8"),
                    extensions=['extra']
                )

            # checks before rendering
            if content == None or selected_dict == None:
                website_logger.error("PAGE ABORTED: 'Blog' page caused an error: content == None or selected_dict == None")
                abort(404)

            # user visits per article
            article_slug = selected_dict["slug"]
            user_articles_reads = users_articles_visits_d[visitor_id] = users_articles_visits_d.get(visitor_id, dict())
            user_articles_reads[article_slug] = user_articles_reads.get(article_slug, 0) + 1

            # unique users per article articles_unique_users_d (counted ONLY when read first time)
            if user_articles_reads[article_slug] == 1:
                articles_unique_reads_d[article_slug] = articles_unique_reads_d.get(article_slug, 0) + 1

            # debug prints
            #print('users_articles_visits_d:', users_articles_visits_d)
            #print('articles_unique_reads_d:', articles_unique_reads_d)

            # sending monitoring raw data
            #increment_user_article_visits(visitor_id, article_slug)
            #increment_unique_article_visits(article_slug)

            # sending monitoring into json
            save_single_var("users_articles_visits_d", users_articles_visits_d)
            save_single_var("articles_unique_reads_d", articles_unique_reads_d)

            # healthy rendering
            result = render_template(
                template,
                start_date=start_date,
                update_date=update_date,
                hero_name=hero_name,

                articles=blog_articles_list,
                selected=selected_dict,
                content=content,

                articles_unique_reads=articles_unique_reads_d
            )
            return result
        except Exception as e:
            website_logger.error(f"PAGE ABORTED: 'Blog' page caused an unexpected error: {e}", exc_info=True)
            abort(404)

    @app.route('/nolink')  # '/' because it's a start page
    def nolink():
        """Start page, 'nolink'"""
        try:
            template = "nolink.html"
            result = render_template(template)
            return result
        except Exception as e:
            website_logger.error(f"PAGE ABORTED: 'Nolink' page caused an unexpected error: {e}", exc_info=True)
            abort(404)


    app.run(
        host=website_host,
        port=website_port,

        debug=website_debug,
        use_reloader=False #so no logs from flask debug mode
    )
    website_logger.info(f"Website is now running at host '{website_host}', port '{website_port}' with debug mode={website_debug}...")


if __name__ == '__main__':
    site_main()
