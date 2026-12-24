from desk import workshop

with workshop(2) as d:
    a = d.open("Ada")
    b = d.open("Sam")
    r = a.send()
    print(a.client.get(r.location).status_code)
    print(b.send(api=True).status_code)
    print(d.state())
