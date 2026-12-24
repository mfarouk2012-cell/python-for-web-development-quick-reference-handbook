from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    url = a.send().location
    for _ in range(3):
        body = a.client.get(url).text
        print("Seat saved" in body, "Confirmed" in body)
