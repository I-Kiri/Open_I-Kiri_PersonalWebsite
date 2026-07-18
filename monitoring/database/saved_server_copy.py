# server.py
"""
I-Kiri's Personal Website v1 (by kuzminais, 20260525)
------------------------------------
A Flask‑based personal website with a blog and a clean and modern CSS dark theme responsive to different devices. All articles are written in Markdown and converted to HTML. The website tracks unique article reads, user sessions, and page visits using in‑memory counters persisted to a JSON file.

USAGE (run and keep running):
    python server.py

NOTES:
  - this version is for Flask debug mode only

TODO:
    - add logger
    - README - requirements from requirements.txt, not hardcode
    - README - secret block -> env through getenv
    - delete sql blocks
    - demo video project presentation

    - translation into three languages
    - hero stack
    - choose final monitoring option (current SQL is slow, JSON isn't persistent enough)
    - deployment version
"""

from re import sub
from unicodedata import normalize
from random import choices
from datetime import datetime
from string import ascii_letters
from pathlib import Path

#import sqlite3

from flask import Flask, render_template, abort, session, request
from markdown import markdown

#from database.recreate_database import db_name_raw, table_name1, table_name2, table_name3, table_name4, table_name5
from monitoring.json_analytics import init_json_file, load_data_from_json, save_single_var
from monitoring.logger import create_logger


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
# tech params
secret_key_path = Path(__file__).parent / "secret/secret_key.txt"
start_date = '2026-05-25'
update_date = str(datetime.now())[:10]

# articles dir
art_dir = Path("static/assets/articles")

# hero info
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


# contact info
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

# projects info
genialmarx_gp_link = website_nolink_page_address
genialmarx_git_link = "https://github.com/littleteam26/GenialMarx"
marketpulse_git_link = "https://github.com/I-Kiri/Open_MarketPulse"


# ── SQL ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
# open connection to the database (raw_data)
#user_db_table = "users"#table_name1
#view_visits_db_table = "views_visits"#table_name2
#users_visits_per_view_db_table = "users_visits_per_view"#table_name3
#users_visits_per_article_db_table = "users_visits_per_article"#table_name4
#articles_unique_visits_db_table = "articles_unique_visits"#table_name5
#db_name = "raw_data"#db_name_raw
#
#conn = sqlite3.connect(
#    f"database/{db_name}.sqlite3",
#    check_same_thread=False # needed to Flask
#)
#cursor = conn.cursor()
#print("Database connection opened")
#
#
#def insert_user_if_new(
#        user_id
#) -> None:
#    """Insert user_id if not present"""
#    cursor.execute(f"SELECT user_id FROM {user_db_table} WHERE user_id = ?", (user_id,))
#    row = cursor.fetchone()
#
#    print(user_id, row)
#    if not row:
#        cursor.execute(f"INSERT INTO {user_db_table} (user_id) VALUES (?)", (user_id,))
#        #conn.commit()
#        print("insert_user_if_new: user_id saved")
#    conn.commit()
#
#
#def increment_view_visits(
#        view_name,
#        increment=1
#) -> None:
#    """Increment new view visit"""
#    cursor.execute(f"SELECT view_visits FROM {view_visits_db_table} WHERE view_name = ?", (view_name,))
#    row = cursor.fetchone()
#    if row:
#        new_counter = row[0] + increment
#        cursor.execute(f"UPDATE {view_visits_db_table} SET view_visits = ? WHERE view_name = ?", (new_counter, view_name))
#        print("increment_view_visits: data updated")
#    else:
#        cursor.execute(f"INSERT INTO {view_visits_db_table} (view_name, view_visits) VALUES (?, ?)", (view_name, increment))
#        print("increment_view_visits: data inserted")
#    conn.commit()
#
#
#def increment_user_view_visits(
#        user_id,
#        view_name,
#        increment=1
#) -> None:
#    """Increment user visits per view"""
#    cursor.execute(f"SELECT view_visits FROM {users_visits_per_view_db_table} WHERE user_id = ? AND view_name = ?", (user_id, view_name))
#    row = cursor.fetchone()
#    if row:
#        new_counter = row[0] + increment
#        cursor.execute(f"UPDATE {users_visits_per_view_db_table} SET view_visits = ? WHERE user_id = ? AND view_name = ?", (new_counter, user_id, view_name))
#        print("increment_user_view_visits: data updated")
#    else:
#        cursor.execute(f"INSERT INTO {users_visits_per_view_db_table} (user_id, view_name, view_visits) VALUES (?, ?, ?)", (user_id, view_name, increment))
#        print("increment_user_view_visits: data inserted")
#    conn.commit()
#
#
#def increment_user_article_visits(
#        user_id,
#        article_slug,
#        increment=1
#) -> None:
#    """Increment user visits per article"""
#    cursor.execute(f"SELECT article_visits FROM {users_visits_per_article_db_table} WHERE user_id = ? AND article_slug = ?", (user_id, article_slug))
#    row = cursor.fetchone()
#    if row:
#        new_counter = row[0] + increment
#        cursor.execute(f"UPDATE {users_visits_per_article_db_table} SET article_visits = ? WHERE user_id = ? AND article_slug = ?", (new_counter, user_id, article_slug))
#        print("increment_user_article_visits: data updated")
#    else:
#        cursor.execute(f"INSERT INTO {users_visits_per_article_db_table} (user_id, article_slug, article_visits) VALUES (?, ?, ?)", (user_id, article_slug, increment))
#        print("increment_user_article_visits: data inserted")
#    conn.commit()
#
#
#def increment_unique_article_visits(
#        article_slug,
#        increment=1
#) -> None:
#    """Increment unique article visits"""
#    cursor.execute(f"SELECT article_unique_visits FROM {articles_unique_visits_db_table} WHERE article_slug = ?", (article_slug,))
#    row = cursor.fetchone()
#    if row:
#        new_counter = row[0] + increment
#        cursor.execute(f"UPDATE {articles_unique_visits_db_table} SET article_unique_visits = ? WHERE article_slug = ?", (new_counter, article_slug))
#        print("increment_unique_article_visits: view_visits updated")
#    else:
#        cursor.execute(f"INSERT INTO {articles_unique_visits_db_table} (article_slug, article_unique_visits) VALUES (?, ?)", (article_slug, increment))
#        print("increment_unique_article_visits: view_visits inserted")
#    conn.commit()


# ── SQL ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
# create json storage if doesn't exist
init_json_file()
# load data from json
json_data = load_data_from_json()


# ── Backend ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def get_secret_key(
        secret_key_path
) -> str:
    """Getting secret key for the website"""
    try:
        with open(secret_key_path, "r") as f:
            secret_key = f.read().strip()
        print("Secret key retrieved.")
        return secret_key
    except (IndexError, FileNotFoundError, IOError) as e:
        raise RuntimeError(f"Failed to read secret key from path: '{secret_key_path}' due to: {e}") from e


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
site_logger, site_logger_path = create_logger(logging_dir=logging_dir)


# ── SiteMain ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def site_main():
    """Main"""
    app = Flask(
        __name__,
        static_folder='static',
        template_folder='templates'
    )
    app.secret_key = get_secret_key(secret_key_path=secret_key_path)


    @app.context_processor
    def inject_request():
        """Requests for navbar undeline in templates"""
        try:
            return {'request': request}
        except Exception as e:
            print("'inject_request' caused an unexpected error, aborted:", e)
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
            print("'Home' page caused an unexpected error, aborted:", e)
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

                genialmarx_googleplay=genialmarx_gp_link,
                genialmarx_github=genialmarx_git_link,

                marketpulse_github=marketpulse_git_link
            )

            return result
        except Exception as e:
            print("'About' page caused an unexpected error, aborted:", e)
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
            #print('users_view_visits_d:', users_view_visits_d)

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
                print("'Blog' page caused an error, aborted:", "content == None or selected_dict == None")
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
            print("'Blog' page caused an unexpected error, aborted:", e)
            abort(404)


    print("Personal site started running...")
    app.run(host='127.0.0.1', port=5000, debug=True)


if __name__ == '__main__':
    site_main()
    #try:
    #    site_main()
    #finally:
    #    conn.close()
    #    print("Database connection closed")
