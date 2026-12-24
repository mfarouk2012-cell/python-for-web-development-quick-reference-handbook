from desk import workshop

with workshop(2) as desk:
    ada = desk.open("Ada")
    sam = desk.open("Sam")
    print(sam.submit(), ada.submit())
    print(sam.submit())
    print(desk.state())
