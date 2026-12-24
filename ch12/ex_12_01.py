from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    a.submit()
    r = a.client.get("/api/workshops/W17")
    print(r.mimetype)
    print(sorted(r.json))
    print(r.json["remaining"])
