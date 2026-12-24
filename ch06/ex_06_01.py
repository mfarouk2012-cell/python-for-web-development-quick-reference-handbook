from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(name="  Ada  ")
    print(r.status_code)
    if r.location:
        page = a.client.get(r.location)
        print("for Ada</h1>" in page.text)
