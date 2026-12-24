from desk import create_app
c = create_app().test_client()
for tail in ("", "?page=0", "?page=2"):
    r = c.get("/catalog" + tail)
    print(r.status_code, r.text.count("<article>"))
