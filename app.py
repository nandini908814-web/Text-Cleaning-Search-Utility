from flask import Flask, request, jsonify, send_from_directory
import re
import unicodedata

app = Flask(__name__, static_folder="static", static_url_path="/static")

def clean_text(text, case_mode="preserve", options=None):
    options = options or {}
    text = unicodedata.normalize("NFKC", text or "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    if options.get("remove_html_tags"):
        text = re.sub(r"<[^>]*>", " ", text)
    if options.get("remove_urls"):
        text = re.sub(r"https?://\S+|www\.\S+", " ", text, flags=re.IGNORECASE)
    if options.get("remove_emojis"):
        emoji_pattern = re.compile(
            "["
            "\U0001F1E0-\U0001F1FF"
            "\U0001F300-\U0001F5FF"
            "\U0001F600-\U0001F64F"
            "\U0001F680-\U0001F6FF"
            "\U0001F700-\U0001F77F"
            "\U0001F780-\U0001F7FF"
            "\U0001F800-\U0001F8FF"
            "\U0001F900-\U0001F9FF"
            "\U0001FA00-\U0001FAFF"
            "\U00002700-\U000027BF"
            "\U00002600-\U000026FF"
            "]+", flags=re.UNICODE
        )
        text = emoji_pattern.sub("", text)
    if options.get("remove_special_chars"):
        text = re.sub(r"[^\w\s.,!?;:'\"()\-]", " ", text, flags=re.UNICODE)

    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    if options.get("remove_blank_lines"):
        lines = [line for line in lines if line]
    cleaned = "\n".join(lines).strip()
    if case_mode == "lower":
        cleaned = cleaned.lower()
    elif case_mode == "upper":
        cleaned = cleaned.upper()
    elif case_mode == "title":
        cleaned = cleaned.title()
    return cleaned

def get_stats(text):
    words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
    letters = [ch for ch in text if ch.isalpha()]
    vowels = sum(ch.lower() in "aeiou" for ch in letters)
    consonants = sum(ch.lower() in "bcdfghjklmnpqrstvwxyz" for ch in letters)
    digits = sum(ch.isdigit() for ch in text)
    spaces = sum(ch.isspace() for ch in text)
    return {
        "characters": len(text),
        "characters_no_spaces": sum(not ch.isspace() for ch in text),
        "words": len(words),
        "letters": len(letters),
        "vowels": vowels,
        "consonants": consonants,
        "digits": digits,
        "spaces": spaces,
        "lines": len(text.splitlines()) if text else 0
    }

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.post("/api/clean")
def api_clean():
    data = request.get_json(silent=True) or {}
    original = data.get("text", "")
    if not isinstance(original, str):
        return jsonify(error="Text must be a string."), 400
    case_mode = data.get("case_mode", "preserve")
    if case_mode not in {"preserve", "lower", "upper", "title"}:
        case_mode = "preserve"
    cleaned = clean_text(original, case_mode, data.get("options", {"remove_blank_lines": bool(data.get("remove_blank_lines", False))}))
    return jsonify(cleaned_text=cleaned, stats=get_stats(cleaned), original_stats=get_stats(original))

@app.post("/api/search")
def api_search():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    query = data.get("query", "")
    if not isinstance(text, str) or not isinstance(query, str):
        return jsonify(error="Text and search query must be strings."), 400
    if not query:
        return jsonify(error="Enter a word or phrase to search."), 400
    case_sensitive = bool(data.get("case_sensitive", False))
    whole_word = bool(data.get("whole_word", False))
    flags = 0 if case_sensitive else re.IGNORECASE
    pattern = re.escape(query)
    if whole_word:
        pattern = r"(?<!\w)" + pattern + r"(?!\w)"
    matches = list(re.finditer(pattern, text, flags))
    return jsonify(
        found=bool(matches),
        count=len(matches),
        positions=[{"start": m.start(), "end": m.end()} for m in matches],
        message=(f'Found {len(matches)} match{"es" if len(matches) != 1 else ""}.' if matches else "No matches found.")
    )
@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory(
        app.root_path,
        'sitemap.xml',
        mimetype='application/xml'
    )
if __name__ == "__main__":
    app.run(debug=True)
