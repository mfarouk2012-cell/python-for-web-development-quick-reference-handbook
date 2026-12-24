from contextlib import closing
from desk import CLAIM, workshop

with workshop(2) as desk:
    with closing(desk.connect()) as db:
        for _ in range(2):
            change = db.execute(CLAIM, ("W17",))
            print(change.rowcount)
        db.rollback()
    print(desk.state())
