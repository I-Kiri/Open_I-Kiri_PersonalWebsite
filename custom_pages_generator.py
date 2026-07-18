# custom_pages_generator.py
"""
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
    - translation into three languages (for dynamic: flask-babel OR babel lib OR language/de_DE.json, config.py). See info at
        https://codingeasypeasy.com/blog/flask-i18n-implementing-internationalization-in-python-web-applications/
        https://phrase.com/blog/posts/flask-app-tutorial-i18n/
    - bettering blog page responsive
    - rewrite README
    - write all the necessary articles
    - create all accounts for the site
    - make an open git push for marketpulse
    - deployment version for GitHub pages
    - push into git
"""

import os
from re import sub
from unicodedata import normalize
from pathlib import Path
from shutil import rmtree, copytree

from jinja2 import Environment, FileSystemLoader
from markdown import markdown

from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
from config import (
    # ── Technical
    #website_host,
    website_port,
    #website_debug,

    start_date,
    update_date,

    # ── Paths
    templates_dir,
    static_dir,
    art_dir,
    output_dir,

    # ── Hero data
    hero_name,
    author_first_name,
    author_surname_name,
    hero_titles_list,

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
) -> list:
    """Read Markdown articles from art_dir, renders HTML content"""
    blog_articles_list = []

    # appending articles dicts
    for file in sorted(art_path.glob("*.md"), key=lambda p: p.name, reverse=True):  # YYYYMMDD_Title.md -> sort by date desc
        #print(file.name, file)

        art_name = file.name[9:].replace(".md", "")
        art_date = file.name[:4] + "-" + file.name[4:6] + "-" + file.name[6:8]
        art_slug = slugify(art_name)
        art_full_path = file#file.absolute()
        art_md_content = file.read_text(encoding="utf-8")
        art_html_content = markdown(art_md_content, extensions=['extra'])

        article = {
            "id": len(blog_articles_list),
            "name": art_name,
            "date": art_date,
            "slug": art_slug,
            "path": art_full_path,
            "html_content": art_html_content
        }
        blog_articles_list.append(article)

    return blog_articles_list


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

    print(f"Generated: {output_path}")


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

    # ── Jinja2 Preparation
    env = Environment(loader=FileSystemLoader(templates_dir))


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

    ## Create templates dir
    #output_template_dir = output_dir / "templates"
    #output_template_dir.mkdir()
    #print("Templates dir created.")

    # Load articles into memory
    articles_list = load_articles(art_path=art_dir)
    print(f"Loaded {len(articles_list)} articles into memory.")

    #print(articles_list)
    #return


    # ── Templates Render
    # Pages original templates
    template_home_name = "home.html"
    template_about_name = "about.html"
    template_blog_name = "blog.html"

    # Home page render
    print("Generating home page...")
    render_page(
        env=env,
        template_name=template_home_name,
        output_path=output_dir / "index.html",
        navbar_active_page="home",
        hero_name=hero_name,
        hero_titles=",".join(hero_titles_list),
        start_date=start_date,
        update_date=update_date,

        # bg-covers as params to apply css rules for body
        body_class="home-cover",
        body_style="background-image: url('/static/assets/img/home-bg.jpg');"
    )

    # About page render
    print("Generating about page...")
    render_page(
        env=env,
        template_name=template_about_name,
        output_path=output_dir / "about.html",
        navbar_active_page="about",
        hero_name=hero_name,
        start_date=start_date,
        update_date=update_date,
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
        genialmarx_github=genialmarx_git_link,
        marketpulse_github=marketpulse_git_link,
        about_dflt_comm_slug=about_dflt_comm_slug,
        about_dflt_monitor_slug=about_dflt_monitor_slug,

        # bg-covers as params to apply css rules for body
        body_class="about-cover",
        body_style="background-image: url('/static/assets/img/about-bg.jpg');"
    )

    # Blog page render
    print("Generating blog index...")
    newest_article = articles_list[0]#if articles_list else None
    render_page(
        env=env,
        template_name=template_blog_name,
        output_path=output_dir / "blog" / "index.html",
        navbar_active_page="blog",
        articles=articles_list,
        selected=newest_article,
    )

    # Articles pages render
    print("Generating individual blog articles...")
    for article in articles_list:
        render_page(
            env=env,
            template_name=template_blog_name,
            output_path=output_dir / "blog" / f"{article['slug']}.html",
            navbar_active_page="blog",
            articles=articles_list,
            selected=article,
        )

    # Log
    print(f"\nBuild completed. Site files are ready at: '{output_dir}'")
    print("     To deploy to GitHub Pages, push the content of 'output/' to the repo's 'docs/' dir or the branch root.")


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    build_site()
    serve_static_site(
        output_path=output_dir,
        port=website_port
    )
