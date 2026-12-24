import csv
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import pytest
from demo import prepare
from desk import workshop, book, create_app

ROOT = Path(__file__).parent
with (ROOT / "index.csv").open(encoding="utf8") as f:
    cases = list(csv.DictReader(f))


@pytest.mark.parametrize("row", cases, ids=lambda x: x["example"])
@pytest.mark.parametrize("script,key", [("example","expected"), ("solution","answer")])
def test_transcript(row, script, key):
    module = row[script][:-3].replace("/", ".")
    out = subprocess.check_output([sys.executable, "-m", module], cwd=ROOT,
                                  text=True, timeout=30)
    assert out.strip() == row[key]


def test_real_insert_failure():
    with workshop() as d, closing(d.connect()) as db:
        db.execute("""CREATE TRIGGER stop BEFORE INSERT ON bookings
                      BEGIN SELECT RAISE(ABORT, 'stopped'); END""")
        with pytest.raises(sqlite3.IntegrityError):
            book(db, "Ada", "Ada")
        assert d.state() == (1, [])


def test_constraints():
    with workshop(2) as d, closing(d.connect()) as db:
        book(db, "Ada", "Ada")
        for sql in ["UPDATE workshops SET remaining=-1",
                    "UPDATE workshops SET remaining=3",
                    "INSERT INTO bookings VALUES (2,'W17','Ada','A')"]:
            with pytest.raises(sqlite3.IntegrityError), db:
                db.execute(sql)
        assert d.state() == (1, ["Ada"])


def test_browser():
    with workshop() as d:
        app = prepare(d)
        c = app.test_client()
        assert c.get("/", follow_redirects=True).status_code == 200
        a = d.open("Ada")
        bad = a.form(name="Ink & Fold", format="foil")
        assert bad.status_code == 422 and 'value="Ink &amp; Fold"' in bad.text
        assert 'aria-describedby="issue"' in bad.text and 'Choose paper' in bad.text
        assert d.state() == (1, [])
        r = a.form(name="  Ink & Fold  ", visitor="Sam")
        assert r.status_code == 303
        for first in [True, False]:
            page = a.client.get(r.location)
            assert ("Seat saved" in page.text) == first
            assert "for Ink &amp; Fold</h1>" in page.text
        assert d.state() == (0, ["Ada"])


def test_api_contract():
    with workshop() as d:
        a = d.open("Ada")
        assert a.client.post("/api/bookings", json={}).status_code == 400
        assert a.api(json=[]).status_code == 422
        assert a.api(json={"name": 42}).status_code == 422
        assert a.api(json={"name":"Ada","format":"foil"}).status_code == 422
        assert d.state() == (1, [])
        r = a.send(api=True)
        assert a.send().location == r.location
        assert a.client.get("/api/workshops").json == [{"id":"W17", "remaining":0}]
        assert d.state() == (0, ["Ada"])


def test_busy_api():
    with workshop() as d, closing(d.connect()) as db:
        v = d.open("Sam")
        d.timeout = 0
        db.execute("BEGIN IMMEDIATE")
        assert v.send(api=True).status_code == 503
        db.rollback()
        assert d.state() == (1, [])
        assert v.send(api=True).status_code == 201


def test_links():
    c = create_app().test_client()
    for page in ("a","0","-4","10000",""):
        assert c.get("/catalog?page="+page).status_code == 400
    assert c.get("/catalog").text.count("<article>") == 2
    assert 'href="/catalog"' in c.get("/catalog?page=2").text
    assert "GET" in c.delete("/hello").allow
