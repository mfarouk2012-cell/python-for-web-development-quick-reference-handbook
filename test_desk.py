from contextlib import closing
from pathlib import Path
import subprocess
import sys
import pytest
from desk import book, overlap, workshop

@pytest.fixture
def desk():
    with workshop() as d:
        yield d

@pytest.mark.parametrize("first,second", [("Ada","Sam"),("Sam","Ada")])
def test_old_page(desk, first, second):
    a,b = desk.open(first),desk.open(second)
    assert a.seen == b.seen == 1
    r = a.send()
    assert r.status_code == 303
    assert b.submit() == 409
    assert a.send().location == r.location
    assert desk.state() == (0,[first])
    for _ in range(2):
        assert first in a.client.get(r.location).text
    assert b.client.get(r.location).status_code == 404
    assert desk.state() == (0,[first])

def test_rollback(desk):
    with closing(desk.connect()) as db:
        with pytest.raises(RuntimeError, match="Interrupted"):
            book(db,"Ada","Ada",fail=True)
    assert desk.state() == (1,[])
    assert desk.open("Sam").submit() == 303

def test_busy(desk):
    v = desk.open("Ada")
    desk.timeout = 0
    with closing(desk.connect()) as db:
        db.execute("BEGIN IMMEDIATE")
        assert v.submit() == 503
        db.rollback()
    assert desk.state() == (1,[])
    assert v.submit() == 303

def test_validation(desk):
    a = desk.open("Ada")
    assert a.client.post("/w/W17",data={"name":"Ada"}).status_code == 400
    assert a.client.post("/w/W17",data={"name":" ", "csrf_token":a.token}).status_code == 422
    assert desk.state() == (1,[])

def test_json(desk):
    a,b = desk.open("Ada"),desk.open("Sam")
    r = a.send(api=True)
    assert r.status_code == 201 and r.location == "/receipt/1"
    again = a.send(api=True)
    assert again.status_code == 200 and again.json == r.json
    assert b.send(api=True).status_code == 409
    assert desk.state() == (0,["Ada"])

def test_same_visitor_across_clients(desk):
    assert desk.open("Ada").submit() == 303
    assert desk.open("Ada").send(api=True).status_code == 200
    assert desk.state() == (0,["Ada"])

def test_two_seats():
    with workshop(2) as d:
        assert sorted(overlap(d)) == [303,303]
        n,people = d.state()
        assert n==0 and sorted(people)==["Ada","Sam"]

@pytest.mark.parametrize("trial",range(20))
def test_race(desk,trial):
    codes=overlap(desk)
    assert sorted(codes)==[303,409]
    assert desk.state()==(0,[("Ada","Sam")[codes.index(303)]])

@pytest.mark.parametrize("key,expected",[
    ("10_01","1\n0\n(1, [])"),
    ("10_02","('new', 1)\n('full', None)\n(0, ['Ada'])"),
    ("10_03","Interrupted before insert\n(1, [])"),
    ("15_01","1 1\n303 409\n(0, ['Ada'])"),
    ("15_02","303 409\n303\n(0, ['Sam'])"),
    ("15_03","[303, 409]\n0 1")])
def test_printed(key,expected):
    file = Path(__file__).parent / ("ch"+key[:2]) / f"ex_{key}.py"
    out=subprocess.check_output([sys.executable,"-m",file.parent.name+"."+file.stem],text=True)
    assert out.strip()==expected
