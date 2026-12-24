from desk import workshop

with workshop() as d:
    c = d.app.test_client()
    r = c.get("/health")
    print(r.status_code, r.json)
    print(d.state())
