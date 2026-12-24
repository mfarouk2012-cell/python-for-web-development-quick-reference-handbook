from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(name="Ada", format="foil")
    print(r.status_code)
    print("Choose paper" in r.text)
    print(d.state())
