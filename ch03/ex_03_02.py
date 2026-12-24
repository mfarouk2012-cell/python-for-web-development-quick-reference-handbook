from flask import request
from desk import create_app
app = create_app()
url = "/catalog?tag=ink&tag=fold"
with app.test_request_context(url):
    print(request.args.get("tag"))
    print(request.args.getlist("tag"))
