from desk import workshop

with workshop() as d:
    c = d.app.test_client()
    for key in ("W17", "W17"):
        r = c.get("/api/workshops",
                  query_string={"id": key})
        print(r.status_code, len(r.json))
