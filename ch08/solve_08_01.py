from desk import workshop

with workshop() as d:
    a = d.open("Sam")
    r = a.form(name="Kim")
    print(d.state())
    print("Kim" in a.client.get(r.location).text)
