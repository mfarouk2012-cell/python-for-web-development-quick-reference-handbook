"""Disposable browser exercise. Use only on your own machine."""
from flask import redirect, session
from desk import workshop


def prepare(desk):
    app = desk.app
    app.testing = False

    @app.before_request
    def select_fixture():
        if "visitor" not in session:
            session["visitor"] = "Ada"

    @app.get("/")
    def home():
        return redirect("/w/W17")

    return app


if __name__ == "__main__":
    with workshop() as desk:
        prepare(desk).run(host="127.0.0.1", port=5050, debug=False, use_reloader=False)
