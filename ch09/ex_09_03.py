from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    b = d.open("Sam")
    print(b.submit())
    print(a.seen, d.open("Ada").seen)
    print(d.state())
