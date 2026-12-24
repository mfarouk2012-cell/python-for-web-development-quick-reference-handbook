from desk import workshop

with workshop(2) as d:
    print(d.state())
    print(d.public()["remaining"])
