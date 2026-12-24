from flask import request
from desk import create_app
app = create_app()
url = "/catalog?q=Ink+%26+Paper"
with app.test_request_context(url):
    print(request.path)
    print(request.args["q"])
