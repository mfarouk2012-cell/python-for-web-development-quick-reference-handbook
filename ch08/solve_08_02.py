from desk import workshop

with workshop() as d:
    a = d.open("Ada")
    with a.client.session_transaction() as s:
        print(s["visitor"])
        print("csrf_token" in s)
