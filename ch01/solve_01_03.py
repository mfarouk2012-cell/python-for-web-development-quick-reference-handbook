from desk import create_app
c = create_app().test_client()
first = c.get("/hello")
again = c.get("/absent")
print(first.data == again.data)
print(again.status_code)
