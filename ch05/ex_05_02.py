from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(who="Ada")
    print(r.status_code)
    print("Name required" in r.text)
    print(d.state())
