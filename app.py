from flask import Flask, render_template, request, redirect, url_for
import json, os, uuid
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "notes.json"

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=4)

@app.route("/")
def index():
    search = request.args.get("search", "").lower()
    notes = load_notes()

    # ✅ SEARCH TITLE + CONTENT
    if search:
        notes = [
            n for n in notes
            if search in n["title"].lower() or search in n["content"].lower()
        ]

    return render_template("index.html", notes=notes, search=search)

@app.route("/add", methods=["POST"])
def add():
    notes = load_notes()

    new_note = {
        "id": str(uuid.uuid4()),
        "title": request.form["title"],
        "content": request.form["content"],
        "pinned": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    notes.append(new_note)
    save_notes(notes)
    return redirect(url_for("index"))

@app.route("/delete/<note_id>")
def delete(note_id):
    notes = load_notes()
    notes = [n for n in notes if n["id"] != note_id]
    save_notes(notes)
    return redirect(url_for("index"))

@app.route("/pin/<note_id>")
def pin(note_id):
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            n["pinned"] = not n["pinned"]
    save_notes(notes)
    return redirect(url_for("index"))

@app.route("/edit/<note_id>", methods=["POST"])
def edit(note_id):
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            n["title"] = request.form["title"]
            n["content"] = request.form["content"]
            n["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")

    save_notes(notes)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)