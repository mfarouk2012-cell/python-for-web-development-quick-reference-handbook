from contextlib import closing
from desk import book, workshop

with workshop() as desk:
    with closing(desk.connect()) as db:
        print(book(db, "Ada", "Ada"))
        print(book(db, "Sam", "Sam"))
    print(desk.state())
