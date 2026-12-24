from desk import workshop

with workshop() as d:
    c = d.app.test_client()
    print(c.get("/lost").status_code)
    r = c.delete("/hello")
    print(r.status_code, "GET" in r.allow)
    print(d.state())
