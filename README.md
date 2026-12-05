# ClearText — Text Cleaning & Search Utility

A responsive web application for cleaning text, searching words or phrases, and viewing text statistics. The frontend uses **HTML, CSS and JavaScript**; the backend uses **Python Flask**.

## Features
- Remove leading/trailing spaces and normalize repeated spaces and tabs.
- Optionally remove blank lines, HTML tags, emojis, URLs, and special symbols.
- Preserve, lowercase, uppercase, or convert text to Title Case.
- Count vowels and consonants in addition to words, characters, letters, and lines.
- Download the cleaned result as a `.txt` file.
- Search the cleaned text with optional case-sensitive and whole-word matching.
- View word, character, letter, and line counts.
- Copy the cleaned result.
- Responsive layout for desktop and mobile.

## Project structure
```text
text-cleaning-search-utility/
├── app.py
├── index.html
├── requirements.txt
├── README.md
└── static/
    ├── style.css
    └── script.js
```

## Run locally (Windows)
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment (recommended):
   ```bash
   py -m venv venv
   ```
5. Activate it:
   ```bash
   venv\\Scripts\\activate
   ```
6. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
7. Start the server:
   ```bash
   py app.py
   ```
8. Open **http://127.0.0.1:5000** in your browser.
9. 🌐website's live URL https://text-cleaning-search-utility.onrender.com

> Do not open `index.html` directly or use Live Server for the full application. The page calls the Python Flask API, so start `app.py` and open the local Flask address.

## API endpoints
- `POST /api/clean` — accepts `text`, `case_mode` (`preserve`, `lower`, `upper`, `title`) and an `options` object with `remove_blank_lines`, `remove_html_tags`, `remove_emojis`, `remove_urls`, and `remove_special_chars`.
- `POST /api/search` — accepts `text`, `query`, `case_sensitive`, and `whole_word`.

## Notes
This is a local educational mini-project. For public deployment, use a Python-capable hosting service (for example, Render or PythonAnywhere); GitHub Pages alone cannot run the Flask backend.
