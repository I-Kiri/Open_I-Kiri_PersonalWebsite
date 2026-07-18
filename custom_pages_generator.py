# custom_pages_generator.py
"""
!!! .css demands version at base.html for unclear (for now) reasons

I-Kiri's Personal Static Website v0.0.3 (by kuzminais, 20260531)
------------------------------------
A static personal website with pages generated via jinja2.
The website has a blog and a CSS theme responsive to different devices. All articles are written in Markdown and converted to HTML.

USAGE:
    - to (re)render pages:
        python custom_pages_generator.py
    - see pages at output/ dir.

NOTES:
  - this version is for development mode only

TODO:
    + convert a dynamic version to a static one
    + translation into three languages (for dynamic: flask-babel OR babel lib OR language/de_DE.json, config.py). See info at
        https://codingeasypeasy.com/blog/flask-i18n-implementing-internationalization-in-python-web-applications/
        https://phrase.com/blog/posts/flask-app-tutorial-i18n/
    + add as the first title "sql dev / system analyst"
    + flags (english and store them but delete from the assets)
    - bettering blog page responsive
    + rewrite README
    + write all the necessary articles
    - create all accounts for the site
    - make an open git push for marketpulse
    - !!! .css demands version at base.html for unclear (for now) reasons
    - deployment version for GitHub pages
    - push into git
"""

import os
from re import sub
from unicodedata import normalize
from pathlib import Path
from shutil import rmtree, copytree
from json import load as jload

from jinja2 import Environment, FileSystemLoader
from markdown import markdown

from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
from config import (
    # ── Technical
    website_port,
    start_date,
    update_date,

    languages_dict,
    default_lang_key,

    # ── Paths
    locales_dir,
    templates_dir,
    static_dir,
    art_dir,
    output_dir,

    # ── Hero contacts
    telegram_user, telegram_link,

    whatsapp_user, whatsapp_link,

    linkedin_user, linkedin_link,

    github_user, github_link,

    google_user, google_link,

    # ── Hero projects
    genialmarx_git_link,

    marketpulse_git_link,

    # ── Special articles slugs
    about_dflt_comm_slug,
    about_dflt_monitor_slug,

)


# ── Helpers ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def slugify(
        i: str
) -> str:
    """My own slugify that passes empty spaces normally"""
    value = normalize('NFKD', i).encode('ascii', 'ignore').decode('ascii')  # to ASCII and lowercase
    value = sub(r'[^\w\s-]', '', value).strip().lower()  # non-letters/numbers/spaces
    return sub(r'[-\s]+', '-', value)    # spaces/hyphens sequences with a single hyphen


def load_articles(
        art_path: Path
) -> (list, list, list):
    """Read Markdown articles from art_dir, renders HTML content"""
    blog_articles_list_en = []
    blog_articles_list_de = []
    blog_articles_list_ru = []

    last_slug = None
    lang_code_name_map = {
        "0": "en",
        "1": "de",
        "2": "ru"
    }
    # appending articles dicts
    for file in sorted(art_path.glob("*.md"), key=lambda p: p.name[:8], reverse=True):  # YYYYMMDD_ID_LANG_Title.md -> sort by date desc (p.name[:8])

        # defining lang code
        file_name_without_ext = file.name.replace(".md", "")
        file_lang_code = file_name_without_ext[11:12]   # !!!important!!! en = 0, de = 1, ru = 2 in 20260530_1_2_Комитет по дефолтам.md

        #print('file_name_without_ext:', file_name_without_ext)
        #print('file_lang_code:', file_lang_code)
        #print('file_name_without_lang_code:', file_name_without_lang_code)
        #print(file.name[11:12])
        #print(file.name[:8])
        #return

        # defining main art atrs except for the slug
        art_lang_code = lang_code_name_map.get(file_lang_code)
        art_id = file_name_without_ext[9:10]
        art_name = file_name_without_ext[13:]
        art_date = file_name_without_ext[:4] + "-" + file_name_without_ext[4:6] + "-" + file_name_without_ext[6:8]
        art_slug = slugify(art_name) if art_lang_code == "en" else last_slug
        art_md_content = file.read_text(encoding="utf-8")
        art_html_content = markdown(art_md_content, extensions=['extra'])

        #print('art_lang_code:', art_lang_code)
        #print('art_id:', art_id)
        #print('art_name:', art_name)
        #print('art_date:', art_date)
        #print('art_slug:', art_slug)
        #print('1last_slug:', last_slug)
        #print('art_md_content:', art_md_content)
        #print('art_html_content:', art_html_content)
        #return

        # storing art depending on the lang code
        article = {
            "id": art_id,
            "name": art_name,
            "date": art_date,
            "slug": art_slug,
            "html_content": art_html_content
        }

        if art_lang_code == "en":
            blog_articles_list_en.append(article)
            last_slug = art_slug
        elif art_lang_code == "de":
            blog_articles_list_de.append(article)
        elif art_lang_code == "ru":
            blog_articles_list_ru.append(article)

        #print('2last_slug:', last_slug)
    #print('blog_articles_list_en:', blog_articles_list_en)
    #print('blog_articles_list_ru:', blog_articles_list_ru)
    #print('blog_articles_list_de:', blog_articles_list_de)

    return blog_articles_list_en, blog_articles_list_de, blog_articles_list_ru


def load_locale(
        locale_path: Path,
        lang_key: str
) -> dict:
    """Load .json locale for chosen language"""
    locale_file = locale_path / f"{lang_key}.json"

    if not locale_file.exists():
        raise FileNotFoundError("ERROR: missing .json file by the path:", locale_file)

    with open(locale_file, 'r', encoding='utf-8') as f:
        return jload(f)


def localized_url(
        html_path: str,
        target_lang: str
) -> str:
    """Convert a relative path from .html to the URL for the target language."""

    # Remove leading/trailing slashes and split
    html_path = html_path.strip("/")
    if html_path == "":
        html_path = "index.html"

    # For the default language, root has no prefix
    if target_lang == default_lang_key: # Default: root URLs without lang prefix
        if html_path == "index.html":
            return "/"
        else:
            return f"/{html_path}"
    else:   # Other: prefix with language code
        if html_path == "index.html":
            return f"/{target_lang}/"
        else:
            return f"/{target_lang}/{html_path}"


def render_page(
        env: Environment(),
        template_name: str,
        output_path: Path,
        **context
) -> None:
    """Render Jinja2 template with the context"""
    template = env.get_template(template_name)
    html = template.render(**context)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")

    print("Generated page by path:", output_path)


def serve_static_site(
        output_path: Path,
        port: int
) -> None:
    # changing working dir
    os.chdir(output_path)

    # creating http handler
    handler = SimpleHTTPRequestHandler

    # serving
    with TCPServer(("", port), handler) as httpd:
        url = f"http://localhost:{port}"
        print(f"Serving '{output_path}' at {url}...")

        httpd.serve_forever()


# ── Site Builder ──────────────────────────────────────────────────────────────────────────────────────────────────────
def build_site():
    print("Site building process started...")

    # ── Data Preparation
    # Clean output directory
    if output_dir.exists():
        rmtree(output_dir)
    output_dir.mkdir(parents=True)
    print(f"Output directory '{output_dir.absolute()}' cleaned.")

    # Copy all static data
    output_static_dir = output_dir / "static"
    copytree(static_dir, output_static_dir)
    print("Static data copied.")

    # Load articles into memory
    #articles_list = load_articles(art_path=art_dir)
    #print(f"Loaded {len(articles_list)} articles into memory.")
    articles_list_en, articles_list_de, articles_list_ru  = load_articles(art_path=art_dir)
    print(f"Loaded {len(articles_list_en)} articles for English language into memory.")
    print(f"Loaded {len(articles_list_de)} articles for German language into memory.")
    print(f"Loaded {len(articles_list_ru)} articles for Russian language into memory.")
    #return


    # ── Jinja2 Preparation
    env = Environment(loader=FileSystemLoader(templates_dir))


    # ── Templates Render
    # Pages original templates
    template_home_name = "home.html"
    template_about_name = "about.html"
    template_blog_name = "blog.html"

    # Render for each language
    for lang_code, lang_name in languages_dict.items():
        print(f"\nRendering pages for {lang_name} ({lang_code})...")

        if lang_code == "en":
            articles_list = articles_list_en
        elif lang_code == "de":
            articles_list = articles_list_de
        elif lang_code == "ru":
            articles_list = articles_list_ru

        #print('articles_list:',articles_list)
        #return

        # 1. Load strings from .json
        strings = load_locale(
            locale_path=locales_dir,
            lang_key=lang_code
        )

        # 2. Decide the output dir
        if lang_code == default_lang_key:
            lang_output_root = output_dir
        else:
            lang_output_root = output_dir / lang_code

        # 3. Helper for templates for cross‑language URLs
        env.globals['localized_url'] = localized_url

        # 4. Strings context
        strings_context = {
            'strings': strings,
            'current_lang': lang_code,
            'other_langs': {key: value for key, value in languages_dict.items()},# if key != lang_code},
        }


        # Home page render
        print("Generating home page...")
        render_page(
            env=env,
            template_name=template_home_name,
            output_path=lang_output_root / "index.html",
            request_path="index.html",
            navbar_active_page="home",

            start_date=start_date,
            update_date=update_date,

            # bg-covers as params to apply css rules for body
            body_class="home-cover",
            body_style="background-image: url('/static/assets/img/home-bg.jpg');",

            # strings data
            **strings_context
        )

        # About page render
        print("Generating about page...")
        render_page(
            env=env,
            template_name=template_about_name,
            output_path=lang_output_root / "about.html",
            request_path="about.html",
            navbar_active_page="about",

            start_date=start_date,
            update_date=update_date,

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
            genialmarx_github=genialmarx_git_link,
            marketpulse_github=marketpulse_git_link,
            about_dflt_comm_slug=about_dflt_comm_slug,
            about_dflt_monitor_slug=about_dflt_monitor_slug,

            # bg-covers as params to apply css rules for body
            body_class="about-cover",
            body_style="background-image: url('/static/assets/img/about-bg.jpg');",

            # strings data
            **strings_context
        )

        # Blog page render
        print("Generating blog index...")
        newest_article = articles_list[0]
        render_page(
            env=env,
            template_name=template_blog_name,
            output_path=lang_output_root / "blog" / "index.html",
            request_path="blog/index.html",
            navbar_active_page="blog",

            start_date=start_date,
            update_date=update_date,

            articles=articles_list,
            selected=newest_article,

            # strings data
            **strings_context
        )

        # Articles pages render
        print("Generating individual blog articles...")
        for article in articles_list:
            render_page(
                env=env,
                template_name=template_blog_name,
                output_path=lang_output_root / "blog" / f"{article['slug']}.html",
                request_path=f"blog/{article['slug']}.html",
                navbar_active_page="blog",

                start_date=start_date,
                update_date=update_date,

                articles=articles_list,
                selected=article,

                # strings data
                **strings_context
            )

    # Log
    print(f"\nBuild completed. Site files are ready at dir:", output_dir)
    print("(!) To deploy to GitHub Pages, push the content of 'docs/' to the repo's 'docs/' dir or the branch root.")


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    build_site()
    serve_static_site(
        output_path=output_dir,
        port=website_port
    )
