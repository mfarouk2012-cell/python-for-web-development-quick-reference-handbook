from desk import workshop
for who in ("Sam", "Ada"):
    with workshop() as d:
        assert d.state() == (1, [])
        print(d.open(who).submit(), d.state())
