from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    url = a.send().location
    r = a.client.get("/receipt/9")
    print(r.status_code, "Confirmed" in r.text)
    print(d.state())
