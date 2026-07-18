# Personal Site - Digital Garden & Portfolio

A Flask‑based personal website with a blog and a clean and modern CSS dark theme responsive to different devices. All articles are written in Markdown and converted to HTML. The website tracks unique article reads, user sessions, and page visits using in‑memory counters persisted to a JSON file.

#### Note: this is a debug version, not made for deployment.

---

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.10 installed
4. Install the required packages (requirements.txt):

```bash
pip install -r requirements.txt
```

## Usage

### Create the secret key

1. Create new folder 'secret/' in the project root and put a new file secret_key.txt there.
2. Put your secret key in the file.

### Run the development server

```bash
python server.py
```
The website will be available at http://127.0.0.1:5000 by default.

#### Note: this version may contains monitoring database files (site/database/*). They aren't currently used in the process but needed for future development.

### Add a new blog article 

1. Place a Markdown (.md) file in the static/assets/articles/ folder.
2. The file name must follow the pattern YYYYMMDD_Title.md (e.g., 20260501_My First Post.md).
3. The website automatically picks up the file on next server start:
- The slug is generated from the title after removing the date prefix.
- The article name (shown in the sidebar) is the title part without the date.
- The date is extracted from the filename.

---

## Features

1. Responsive CSS style with background images, gradients, animations and custom lists.
2. Blog system with articles stored as Markdown files and rendered via markdown library.
3. Clean URL slugs for blog posts (all accessible at /blog/article-slug).
4. Sidebar with active article highlight – shows article name, date, and unique read count (with eye icon).
5. Home page with Typed.js integration.
6. Website monitoring via simple file‑based system that works across server restarts:
- Unique visitor tracking via Flask session.
- Page view counters per route (/, /about, /blog).
- Per‑user page view history.
- Per‑user article read history.
- Unique read counters per article.


## Project Structure
```plain
├── server.py                       # Flask application with routes, analytics, and Markdown processing
├── database/
│   ├── recreate_database.py        # Script to recreate SQLite tables
│   └── raw_data.sqlite3            # SQLite database
├── monitoring/
│   ├── json_analytics.py           # Script to create JSON file, load data from it into python variables and rewrite JSON dictionary with new data by key
│   └── analytics_data.json         # JSON storage
├── static/
│   ├── assets/
│   │   ├── articles/               # Markdown files (YYYYMMDD_Title.md)
│   │   ├── css/
│   │   │   ├── style.css          # All used CSS styles
│   │   │   └── dict.css           # CSS style dictionary for easier manual change and change tracking
│   │   ├── img/                   # Logos, background images, reads count icon
│   │   └── js/            
│   │       └── titles_typed.js    # Typed.js initialisation for home page  
├── templates/
│   ├── about.html                 # About page: intro, projects, contact, languages
│   ├── blog.html                  # Blog page: sidebar + article container
│   ├── footer.html                # Footer part: website footer
│   ├── home.html                  # Hero page: intro with typed titles
│   └── navbar.html                # Navbar part: base layout with navigation, includes footer and pages
├── requirements.txt               # Project requirements
└── README.md
```
