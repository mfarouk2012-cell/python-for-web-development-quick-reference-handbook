from desk import create_app
app = create_app({"GREETING": "Hi"})
client = app.test_client()
r = client.get("/hello")
print(r.status_code, r.mimetype)
print(r.text)
