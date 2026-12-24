from desk import workshop

with workshop(2) as d:
    a = d.open("Ada")
    b = d.open("Sam")
    for v in (a, a, b):
        r = v.send(api=True)
        print(r.status_code, r.json)
    print(d.state())
