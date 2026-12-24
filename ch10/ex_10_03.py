from contextlib import closing
from desk import book, workshop

with workshop() as desk:
    with closing(desk.connect()) as db:
        try:
            book(db, "Ada", "Ada", fail=True)
        except RuntimeError as error:
            print(error)
    print(desk.state())
