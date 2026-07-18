# Personal Site - Digital Garden & Portfolio 

A static site generator that builds a multilingual personal website with a home, about and blog pages, using Jinja2 templates, Markdown articles, and JSON locale files.
The generated site is fully static and SEO‑friendly, almost ready for GitHub Pages deployment.

<b>This version is for debug mode only.</b>

---

## Features

- **Static output** - All pages are pre‑rendered as HTML; no server‑side logic required.
- **Multilingual** - English (default), German, and Russian with language‑specific content and URL prefixes (`/de/`, `/ru/`).
- **Markdown blog** - Articles are written in Markdown, with optional language‑specific versions and automatic slug generation.
- **Localised UI** - All texts (navbar, footer, about page, etc.) are loaded from JSON locale files.
- **Language switcher** - Flags in the navbar link to the same page in other languages.
- **Clean URLs** - `example.com/home.html`, `example.com/de/home.html`, etc.
- **Responsive design** - Dark theme with custom CSS, gradients, and animations.

---

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.10 installed
4. Install the required packages from requirements.txt:

```bash
pip install -r requirements.txt
```

##  Usage

1. Build the site via running the generator:

```bash
python custom_pages_generator.py
```

All the pages will be built into the docs/ directory.

2. Preview locally

The generator automatically starts a local HTTP server after building:

```bash
Serving 'docs' at http://localhost:5000...
```

Leave the server running and open your browser at http://localhost:5000 to see the site.

---

## Project Structure
```text
├── custom_pages_generator.py   # Main build script
├── config.py                   # Configuration (paths, languages, contacts, etc.)
├── requirements.txt            # Python dependencies
├── locales/                    # JSON locale files
│   ├── en.json
│   ├── de.json
│   └── ru.json
├── templates/                  # Jinja2 templates
│   ├── base.html
│   ├── navbar.html
│   ├── footer.html
│   ├── home.html
│   ├── about.html
│   └── blog.html
├── static/                     # Static assets (copied to output)
│   └── assets/
│       ├── css/
│       │   └── style.css
│       ├── img/                # Backgrounds, flags, icons
│       └── js/
│           └── titles_typed.js
├── articles/                   # Markdown source files
│   ├── 20260619_1_0_My First Post.md
│   ├── 20260619_1_1_Mein erster Post.md
│   ├── 20260619_1_2_Мой первый пост.md
│   └── ...
└── docs/                       # Generated site (ready for deployment)
    ├── static/
    ├── index.html              # English home
    ├── about.html
    ├── blog/
    │   ├── index.html
    │   └── my-first-post.html
    ├── de/                     # German version
    │   ├── index.html
    │   ├── about.html
    │   └── blog/
    │       ├── index.html
    │       └── my-first-post.html
    └── ru/                     # Russian version
        └── ...
```

## Customisation

### 1. Edit content in JSON locale files as you like.

All the three files can be located by the paths:
- locales/en.json;
- locales/de.json;
- locales/ru.json

### 2. Do the same with config.py.

The file stores important dates, links, paths and hardcoded slugs for articles mentioned in the pages' bodies.

### 3. Add a new blog article

Place a Markdown file (.md) in the articles/ folder.

The file name must follow this pattern:

```text
YYYYMMDD_ID_LANG_Title.md
    YYYYMMDD - Date (e.g., 20260619);
    ID - article's hardcoded id, the same for different translations of the same article;
    LANG - 0 for English, 1 for German, 2 for Russian 

Example: 20260101_1_0_My First Post.md
         20260101_1_1_Mein erster Post.md
         20260101_1_2_Мой первый пост.md
```

<b>Important</b>: The article slug is shared across languages - the English version defines the slug; other languages reuse it.

The article will appear in the blog list for the corresponding language after rebuilding.

---

# License

This project is open source - feel free to use and adapt it for your own personal site.
