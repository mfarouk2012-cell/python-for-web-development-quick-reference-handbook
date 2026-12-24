from desk import create_app
c = create_app().test_client()
html = c.get("/catalog").text
print(html.count("<main>"))
print(html.count("<article>"))
