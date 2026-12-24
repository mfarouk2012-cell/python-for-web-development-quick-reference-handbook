from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    b = d.open("Sam")
    url = a.send().location
    print(a.client.get(url).status_code)
    print(b.client.get(url).status_code)
