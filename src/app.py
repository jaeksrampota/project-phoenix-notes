"""Project Phoenix — a funky little notes app. 😜🎉

A single-file Flask app (CodeNOW "Shape A"). Notes are kept in memory, so they
reset when the app restarts — that keeps it dead simple and crash-proof.
Every note gets a random funky emoji smiley when you create it.
"""

import os
import random

from flask import Flask, request, redirect
from markupsafe import escape  # ships with Flask, no extra dependency

app = Flask(__name__)

# A pile of funky smileys — one gets stamped onto each new note at random.
FUNKY_SMILEYS = [
    "😜", "🤪", "😎", "🤩", "🥳", "😝", "🤯", "🫠", "😹", "👽",
    "🤖", "🦄", "🔥", "✨", "🎉", "😻", "🤠", "🥸", "😈", "👾",
]

# In-memory store: list of {"id": int, "text": str, "emoji": str}.
NOTES = []
_next_id = 1


PAGE_CSS = """
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 100vh;
    font-family: "Comic Sans MS", "Segoe UI", system-ui, sans-serif;
    background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 25%, #fbc2eb 50%, #a18cd1 75%, #84fab0 100%);
    background-size: 400% 400%;
    animation: funkyBg 18s ease infinite;
    color: #2b2b2b;
  }
  @keyframes funkyBg {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
  }
  .wrap { max-width: 760px; margin: 0 auto; padding: 32px 20px 64px; }
  h1 {
    text-align: center;
    font-size: 2.6rem;
    margin: 8px 0 4px;
    text-shadow: 2px 2px 0 #fff, 4px 4px 0 rgba(0,0,0,0.15);
  }
  h1 .wobble { display: inline-block; animation: wobble 1.6s ease-in-out infinite; }
  @keyframes wobble {
    0%,100% { transform: rotate(-12deg) scale(1); }
    50% { transform: rotate(12deg) scale(1.25); }
  }
  .tagline { text-align: center; font-size: 1.05rem; margin: 0 0 24px; opacity: 0.85; }
  form.add {
    display: flex; gap: 10px; margin: 0 auto 28px;
    background: rgba(255,255,255,0.65);
    padding: 14px; border-radius: 18px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  }
  form.add input[type=text] {
    flex: 1; border: none; border-radius: 12px; padding: 12px 14px;
    font-size: 1rem; font-family: inherit; outline: none;
  }
  .btn {
    border: none; cursor: pointer; font-family: inherit; font-weight: bold;
    border-radius: 12px; padding: 12px 18px; font-size: 1rem;
    background: linear-gradient(135deg, #ff6ec4, #7873f5); color: #fff;
    box-shadow: 0 4px 0 rgba(0,0,0,0.2); transition: transform 0.08s ease;
  }
  .btn:active { transform: translateY(3px); box-shadow: 0 1px 0 rgba(0,0,0,0.2); }
  .notes { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 16px; }
  .note {
    background: rgba(255,255,255,0.9);
    border-radius: 18px; padding: 18px 16px 14px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.18);
    position: relative; transform: rotate(-1.4deg);
    transition: transform 0.15s ease;
    word-wrap: break-word; overflow-wrap: anywhere;
  }
  .note:nth-child(even) { transform: rotate(1.6deg); }
  .note:hover { transform: rotate(0deg) scale(1.03); }
  .note .emoji { font-size: 2.2rem; display: block; margin-bottom: 8px; }
  .note .text { font-size: 1.05rem; line-height: 1.4; }
  .note .del {
    position: absolute; top: 8px; right: 10px;
    background: none; border: none; cursor: pointer; font-size: 1.1rem; opacity: 0.5;
  }
  .note .del:hover { opacity: 1; }
  .empty { text-align: center; font-size: 1.2rem; margin-top: 40px; opacity: 0.8; }
</style>
"""


def render_page():
    if NOTES:
        cards = []
        for note in NOTES:
            safe_text = str(escape(note["text"]))
            cards.append(
                '<div class="note">'
                '<form method="post" action="/delete/' + str(note["id"]) + '">'
                '<button class="del" title="Delete">❌</button></form>'
                '<span class="emoji">' + note["emoji"] + '</span>'
                '<div class="text">' + safe_text + '</div>'
                '</div>'
            )
        notes_html = '<div class="notes">' + "".join(cards) + '</div>'
    else:
        notes_html = '<p class="empty">No notes yet — jot something funky! 🎈</p>'

    return (
        "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
        "<title>Project Phoenix Notes 😜</title>" + PAGE_CSS +
        "</head><body><div class=\"wrap\">"
        "<h1>Project Phoenix <span class=\"wobble\">😜</span> Notes</h1>"
        "<p class=\"tagline\">Your funky little notepad — every note gets a random smiley! 🎉</p>"
        "<form class=\"add\" method=\"post\" action=\"/add\">"
        "<input type=\"text\" name=\"text\" placeholder=\"What's on your mind? ✍️\" maxlength=\"280\" autofocus>"
        "<button class=\"btn\" type=\"submit\">Add ✨</button>"
        "</form>" + notes_html +
        "</div></body></html>"
    )


@app.route("/")
def index():
    return render_page()


@app.route("/add", methods=["POST"])
def add():
    global _next_id
    text = request.form.get("text", "").strip()
    if text:
        NOTES.append({
            "id": _next_id,
            "text": text[:280],
            "emoji": random.choice(FUNKY_SMILEYS),
        })
        _next_id += 1
    return redirect("/")


@app.route("/delete/<int:note_id>", methods=["POST"])
def delete(note_id):
    global NOTES
    NOTES = [n for n in NOTES if n["id"] != note_id]
    return redirect("/")


@app.route("/health")
def health():
    return {"status": "UP"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 80))
    app.run(host="0.0.0.0", port=port)
