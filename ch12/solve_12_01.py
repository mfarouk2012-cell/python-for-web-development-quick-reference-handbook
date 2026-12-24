from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    print(a.seen)
    r = a.client.get("/api/workshops/W17")
    print(r.mimetype)
    print(sorted(r.json))
    print(r.json["remaining"])
