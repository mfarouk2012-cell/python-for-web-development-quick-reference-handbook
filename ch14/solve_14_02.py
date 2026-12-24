from desk import workshop

with workshop() as d:
    a = d.open("Sam")
    r = a.send()
    assert r.status_code == 303
    page = a.client.get(r.location)
    assert "Sam" in page.text
    assert d.state() == (0, ["Sam"])
    print(page.status_code)
