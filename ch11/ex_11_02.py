from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    first = a.send()
    print(d.state()[0])
    again = a.send()
    print(again.status_code)
    print(again.location == first.location)
