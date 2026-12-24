from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    print(a.api(data="x").status_code)
    r = a.api(data="{", content_type="application/json")
    print(r.status_code)
    print(a.api(json={"name": "Ada"}).status_code)
    print(d.state())
