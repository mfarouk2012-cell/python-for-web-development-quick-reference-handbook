from desk import create_app
c = create_app().test_client()
html = c.get("/catalog?q=ink").text
print(html.count("<main>"))
print(html.count("<article>"))
