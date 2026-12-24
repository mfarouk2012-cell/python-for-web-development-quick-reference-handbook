from flask import url_for
from desk import workshop

with workshop() as d:
    with d.app.test_request_context():
        path = url_for("show", key="W17")
    print(path)
    print(d.app.test_client().get(path).status_code)
