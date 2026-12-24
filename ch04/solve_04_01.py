from desk import create_app
c = create_app().test_client()
r = c.get("/catalog?q=binding")
print(r.text.count("<article>"))
print("Ink &amp; Paper" in r.text)
