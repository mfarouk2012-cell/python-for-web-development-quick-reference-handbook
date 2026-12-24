from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.send()
    assert r.status_code == 303
    page = a.client.get(r.location)
    assert "Ada" in page.text
    assert d.state() == (0, ["Ada"])
    print(page.status_code)
