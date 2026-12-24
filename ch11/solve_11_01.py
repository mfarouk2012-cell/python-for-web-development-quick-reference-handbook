from contextlib import closing
from desk import workshop

with workshop(2) as d:
    a = d.open("Ada")
    print(a.submit(), d.open("Sam").submit())
    sql = "SELECT workshop, visitor FROM bookings"
    with closing(d.connect()) as db:
        print(db.execute(sql).fetchall())
    print(d.state()[0])
