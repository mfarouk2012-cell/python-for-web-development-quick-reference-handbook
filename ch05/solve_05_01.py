from desk import workshop

with workshop() as d:
    html = d.open("Ada").client.get("/w/W17").text
    print('for="name"' in html)
    print('id="who" name="name"' in html)
