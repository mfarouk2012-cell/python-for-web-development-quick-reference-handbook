from desk import workshop

with workshop() as d:
    c = d.app.test_client()
    r = c.get("/api/workshops/W17")
    print(r.status_code, r.is_json)
    print(r.json.get("error", "Found"))
