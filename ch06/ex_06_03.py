from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    r = a.form(name="Ada", format="foil")
    print('value="Ada"' in r.text)
    print('role="alert"' in r.text)
    print("Choose paper" in r.text)
