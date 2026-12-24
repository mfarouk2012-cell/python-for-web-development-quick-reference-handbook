from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(name="Kim")
    print(d.state())
    print("Kim" in a.client.get(r.location).text)
