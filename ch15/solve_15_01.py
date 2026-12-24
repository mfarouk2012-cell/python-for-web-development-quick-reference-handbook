from desk import workshop

with workshop() as desk:
    ada = desk.open("Ada")
    result = ada.submit()
    sam = desk.open("Sam")
    print(ada.seen, sam.seen)
    print(result, sam.submit())
    print(desk.state())
