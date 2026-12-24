from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    body = {"name": "Ada", "csrf_token": a.token}
    r = a.client.post("/w/W17", data=body)
    print(r.status_code, d.state())
