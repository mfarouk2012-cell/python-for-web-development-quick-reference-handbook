from desk import create_app
c = create_app().test_client()
r = c.get("/catalog?q=glass")
print(r.status_code)
print("Clear filters" in r.text)
print('href="/catalog"' in r.text)
