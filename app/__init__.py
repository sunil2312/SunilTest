"""Learning Tracker - log daily coding sessions and see weekly progress."""
import sqlite3
from datetime import date
from pathlib import Path

from flask import Flask, g, redirect, render_template, request, url_for, flash

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    day TEXT NOT NULL,
    week INTEGER NOT NULL,
    topic TEXT NOT NULL,
    minutes INTEGER NOT NULL,
    notes TEXT DEFAULT '',
    done INTEGER NOT NULL DEFAULT 0
);
"""


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY="dev",
        DATABASE=str(Path(app.instance_path) / "tracker.db"),
    )
    if test_config:
        app.config.update(test_config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    def get_db() -> sqlite3.Connection:
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory = sqlite3.Row
            g.db.executescript(SCHEMA)
        return g.db

    @app.teardown_appcontext
    def close_db(_exc):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.route("/")
    def index():
        db = get_db()
        week = request.args.get("week", type=int)
        if week:
            rows = db.execute(
                "SELECT * FROM sessions WHERE week = ? ORDER BY day DESC, id DESC", (week,)
            ).fetchall()
        else:
            rows = db.execute("SELECT * FROM sessions ORDER BY day DESC, id DESC").fetchall()
        summary = db.execute(
            "SELECT week, COUNT(*) AS n, SUM(minutes) AS mins, SUM(done) AS done "
            "FROM sessions GROUP BY week ORDER BY week"
        ).fetchall()
        return render_template(
            "index.html", sessions=rows, summary=summary, week=week, today=date.today().isoformat()
        )

    @app.post("/add")
    def add():
        f = request.form
        topic = f.get("topic", "").strip()
        try:
            minutes = int(f.get("minutes", ""))
            week = int(f.get("week", "1"))
        except ValueError:
            minutes = week = -1
        if not topic or minutes <= 0 or week <= 0:
            flash("Topic, positive minutes and week are required.")
            return redirect(url_for("index"))
        get_db().execute(
            "INSERT INTO sessions (day, week, topic, minutes, notes) VALUES (?, ?, ?, ?, ?)",
            (f.get("day") or date.today().isoformat(), week, topic, minutes, f.get("notes", "").strip()),
        )
        get_db().commit()
        return redirect(url_for("index"))

    @app.post("/toggle/<int:sid>")
    def toggle(sid: int):
        get_db().execute("UPDATE sessions SET done = 1 - done WHERE id = ?", (sid,))
        get_db().commit()
        return redirect(request.referrer or url_for("index"))

    @app.post("/delete/<int:sid>")
    def delete(sid: int):
        get_db().execute("DELETE FROM sessions WHERE id = ?", (sid,))
        get_db().commit()
        return redirect(request.referrer or url_for("index"))

    return app
