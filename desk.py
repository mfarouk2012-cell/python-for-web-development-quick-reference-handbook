"""Workshop Desk. A local teaching fixture, with optional loopback demo."""
import re
import secrets
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from flask import Flask, abort, jsonify, redirect, render_template_string, request, session
from flask_wtf.csrf import CSRFProtect

CLAIM = """UPDATE workshops
SET remaining = remaining - 1
WHERE id = ? AND remaining > 0"""
from flask import flash, get_flashed_messages, url_for
from jinja2 import DictLoader

FORM = """<!doctype html><html lang="en"><title>Workshop W17</title>
<h1>Bookbinding workshop</h1><p>Seats left: {{ seats }}</p>
<form method="post"><input name="csrf_token" type="hidden" value="{{ csrf_token() }}">
<label for="who">Display name</label>
<input id="who" name="name" value="{{ name }}" aria-describedby="issue">
<label for="mode">Format</label>
<select id="mode" name="format" aria-describedby="issue">
<option value="paper">Paper</option></select>
<button>Book</button></form><p id="issue" role="alert">{{ message }}</p></html>"""
TEMPLATES = {
    "base.html": '<!doctype html><title>Desk</title><main>{% block body %}{% endblock %}</main>',
    "list.html": """{% extends "base.html" %}{% block body %}
{% for title in titles %}<article>{{ title }}</article>
{% else %}<a href="{{ url_for('catalog') }}">Clear filters</a>{% endfor %}
{% endblock %}"""
}

def create_app(config=None):
    app = Flask(__name__)
    app.secret_key = secrets.token_bytes(32)
    app.config.update(GREETING="Welcome", TESTING=True)
    app.config.update(config or {})
    app.jinja_loader = DictLoader(TEMPLATES)
    CSRFProtect(app)

    @app.get("/hello")
    def hello():
        return app.response_class(app.config["GREETING"], mimetype="text/plain")

    @app.get("/catalog")
    def catalog():
        page = request.args.get("page", "1")
        if not re.fullmatch(r"[1-9][0-9]{0,3}", page):
            return "Invalid page", 400
        titles = ["Ink & Paper", "Binding"]
        term = request.args.get("q", "").casefold()
        matches = [t for t in titles if term in t.casefold()] if page == "1" else []
        return render_template_string('{% extends "list.html" %}', titles=matches)

    return app

def book(db, visitor, label, *, fail=False):
    # The caller passes a fresh connection. Commit happens on clean exit.
    with db:
        db.execute("BEGIN IMMEDIATE")
        if not db.execute("SELECT 1 FROM workshops WHERE id=?", ("W17",)).fetchone():
            raise LookupError("Unknown workshop")
        prior = db.execute(
            "SELECT id FROM bookings WHERE workshop=? AND visitor=?",
            ("W17", visitor)).fetchone()
        if prior:
            return "repeat", prior[0]
        if db.execute(CLAIM, ("W17",)).rowcount == 0:
            return "full", None
        if fail:
            raise RuntimeError("Interrupted before insert")
        cursor = db.execute(
            "INSERT INTO bookings(workshop,visitor,label) VALUES (?,?,?)",
            ("W17", visitor, label))
        return "new", cursor.lastrowid

class Desk:
    def __init__(self, path, capacity):
        self.path = path
        self.timeout = 5
        with closing(self.connect()) as db, db:
            db.executescript("""
                CREATE TABLE workshops(id TEXT PRIMARY KEY,
                    capacity INTEGER NOT NULL CHECK(capacity >= 0),
                    remaining INTEGER NOT NULL CHECK(remaining BETWEEN 0 AND capacity));
                CREATE TABLE bookings(id INTEGER PRIMARY KEY,
                    workshop TEXT NOT NULL REFERENCES workshops(id),
                    visitor TEXT NOT NULL, label TEXT NOT NULL,
                    UNIQUE(workshop, visitor));
            """)
            db.execute("INSERT INTO workshops VALUES ('W17',?,?)", (capacity, capacity))
        app = self.app = create_app()

        @app.get("/health")
        def health():
            return jsonify(ready=self.state()[0] >= 0)

        @app.get("/api/workshops")
        def collection():
            key = request.args.get("id", "W17")
            return jsonify([self.public()] if key == "W17" else [])

        @app.get("/api/workshops/<key>")
        def detail(key):
            if key != "W17":
                return jsonify(error="Unknown workshop"), 404
            return jsonify(self.public())

        @app.get("/w/<key>")
        def show(key):
            if key != "W17":
                abort(404)
            return render_template_string(FORM, seats=self.state()[0], name="", message="")

        @app.get("/receipt/<int:number>")
        def receipt(number):
            with closing(self.connect()) as db:
                row = db.execute("SELECT label FROM bookings WHERE id=? AND visitor=?",
                                 (number, session.get("visitor"))).fetchone()
            if row is None:
                abort(404)
            return render_template_string("<p>{{ get_flashed_messages()|join }}</p><h1>Confirmed for {{ name }}</h1>", name=row[0])

        @app.post("/w/W17")
        @app.post("/api/bookings")
        def reserve():
            api = request.path == "/api/bookings"
            data = request.get_json() if api else request.form
            label = data.get("name") if isinstance(data, dict) else None
            visitor = session.get("visitor")
            if not visitor:
                abort(403)
            issue = ""
            if not isinstance(label, str) or not label.strip():
                issue = "Name required"
                label = ""
            elif data.get("format", "paper") != "paper":
                issue = "Choose paper"
            if issue:
                if api:
                    return jsonify(error=issue), 422
                return render_template_string(FORM, seats=self.state()[0], name=label,
                                              message=issue), 422
            with closing(self.connect()) as db:
                # Optional test gate immediately before the transaction.
                gate = app.config.get("TEST_GATE")
                if gate:
                    gate.wait(timeout=10)
                try:
                    outcome, number = book(db, visitor, label.strip())
                except sqlite3.OperationalError as exc:
                    if exc.sqlite_errorcode not in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                        raise
                    return (jsonify(error="Retry") if api else "Please retry"), 503
            if outcome == "full":
                return (jsonify(error="Full") if api else "Workshop full"), 409
            url = f"/receipt/{number}"
            if api:
                return jsonify(id=number), (201 if outcome == "new" else 200), {"Location": url}
            if outcome == "new":
                flash("Seat saved")
            return redirect(url, code=303)

    def public(self):
        return {"id": "W17", "remaining": self.state()[0]}

    def connect(self):
        db = sqlite3.connect(self.path, timeout=self.timeout, isolation_level="DEFERRED")
        db.execute("PRAGMA foreign_keys=ON")
        return db

    def state(self):
        with closing(self.connect()) as db:
            seats = db.execute("SELECT remaining FROM workshops WHERE id='W17'").fetchone()[0]
            people = db.execute("SELECT visitor FROM bookings ORDER BY id").fetchall()
            return seats, [row[0] for row in people]

    def open(self, visitor):
        return Visitor(self.app, visitor)

class Visitor:
    def __init__(self, app, visitor):
        self.client = app.test_client()
        self.name = visitor
        if visitor not in ("Ada", "Sam"):
            raise ValueError("Unknown fixture")
        with self.client.session_transaction() as s:
            s["visitor"] = visitor
        page = self.client.get("/w/W17").get_data(as_text=True)
        self.seen = int(re.search(r"Seats left: (\d+)", page)[1])
        self.token = re.search(r'name="csrf_token" type="hidden" value="([^"]+)"', page)[1]

    def send(self, api=False):
        if api:
            return self.client.post("/api/bookings", json={"name": self.name},
                                    headers={"X-CSRFToken": self.token})
        return self.client.post("/w/W17", data={"name": self.name, "csrf_token": self.token})

    def form(self, **fields):
        return self.client.post("/w/W17", data={"csrf_token": self.token, **fields})

    def api(self, **options):
        return self.client.post("/api/bookings", headers={"X-CSRFToken": self.token}, **options)

    def submit(self):
        return self.send().status_code

@contextmanager
def workshop(capacity=1):
    with TemporaryDirectory() as folder:
        yield Desk(Path(folder) / "workshop.db", capacity)

def overlap(desk):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    visitors = [desk.open(name) for name in ("Ada", "Sam")]
    desk.app.config["TEST_GATE"] = Barrier(2)
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            return list(pool.map(lambda v: v.submit(), visitors))
    finally:
        desk.app.config.pop("TEST_GATE", None)
