from desk import workshop

with workshop() as d:
    c = d.app.test_client()
    r = c.get("/w/W99")
    print(r.status_code)
    print("Seats left: 1" in r.text)
    print(d.state())
