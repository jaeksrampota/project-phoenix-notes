# Project Phoenix Notes 😜🎉

A funky little notes app. Type a note, hit **Add**, and it lands on a colorful
sticky card stamped with a random funky emoji smiley. Delete any note with ❌.

Built with **Flask** as a single-file app — no database, no build step. Notes
live in memory, so they reset when the app restarts (that's on purpose — it
keeps things dead simple).

## Run it locally

On Windows the Python launcher is `py`:

```powershell
py -m pip install -r requirements.txt
$env:PORT = 5000          # port 80 needs admin; override it locally
py src/app.py
```

Then open http://localhost:5000

(On macOS/Linux use `python3` and `PORT=5000 python3 src/app.py`.)

## Routes

| Route            | Method | What it does                     |
| ---------------- | ------ | -------------------------------- |
| `/`              | GET    | The notepad                      |
| `/add`           | POST   | Add a note (text is escaped)     |
| `/delete/<id>`   | POST   | Delete a note                    |
| `/health`        | GET    | Liveness probe → `{"status":"UP"}` |
