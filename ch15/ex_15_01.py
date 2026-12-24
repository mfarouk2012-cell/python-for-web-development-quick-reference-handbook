from desk import workshop

with workshop() as desk:
    ada = desk.open("Ada")
    sam = desk.open("Sam")
    print(ada.seen, sam.seen)
    print(ada.submit(), sam.submit())
    print(desk.state())
