from desk import workshop

with workshop(0) as d:
    print(d.state())
    print(d.public()["remaining"])
