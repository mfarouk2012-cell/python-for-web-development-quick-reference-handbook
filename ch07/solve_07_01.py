from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(name="")
    print(r.status_code)
    print(r.location)
