from desk import workshop
for who in ("Ada", "Sam"):
    with workshop() as d:
        assert d.state() == (1, [])
        print(d.open(who).submit(), d.state())
