from contextlib import closing
from desk import workshop

with workshop() as d:
    sql = "SELECT remaining FROM workshops WHERE id=?"
    with closing(d.connect()) as db:
        row = db.execute(sql, ("W22",)).fetchone()
        print(row)
