from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.send(api=True)
    r = a.send(api=True)
    print(r.status_code, r.json["id"])
    print(r.location)
    print(a.client.get(r.location).mimetype)
