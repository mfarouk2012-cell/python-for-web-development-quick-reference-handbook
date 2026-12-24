from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    url = a.send().location
    r = a.form(name="Ada")
    print(url == r.location)
    html = a.client.get(r.location).text
    print("Ada" in html, "Kim" in html)
