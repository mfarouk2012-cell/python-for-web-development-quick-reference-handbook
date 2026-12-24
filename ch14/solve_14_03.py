from desk import workshop

with workshop(2) as d:
    a = d.open("Ada")
    form = a.send()
    api = a.send(api=True)
    assert api.status_code == 200
    assert api.location == form.location
    print(api.json, d.state())
