from desk import create_app
app = create_app({"GREETING": "Studio"})
c = app.test_client()
print(c.get("/hello").text)
print(create_app().config["GREETING"])
