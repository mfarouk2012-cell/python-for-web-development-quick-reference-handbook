# Python for Web Development Quick Reference Handbook

*Illustrated Flask Examples for Building Web Forms, Working with SQLite, and Testing APIs*

Python Quick Reference Series · Volume 06 · Mohamed Farouk · Code Simplified Press

Two visitors see one last seat. Open [the two forms](ch15/ex_15_01.py), [reverse the order](ch15/ex_15_02.py), then [overlap the writes](ch15/ex_15_03.py). Can you predict the saved row? [Read the booking service](desk.py) and [inspect the tests](test_desk.py).

[Download all code and tests](https://github.com/mfarouk2012-cell/python-for-web-development-quick-reference-handbook/archive/refs/heads/main.zip) · [Find a printed page](index.csv) · [License](LICENSE.md)

## Run from the extracted project root

Use CPython 3.12. The book examples were checked with 3.12.16, SQLite 3.55.0 and Debian 13. In Windows Command Prompt replace the source line with .venv\Scripts\activate.bat and use py -3.12 for the first command if necessary.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ch01.ex_01_01
python -m ch15.ex_15_01
python -m ch15.solve_15_01
python -m pytest -q
```

Use module notation from the directory containing desk.py so Python can find shared code. The index records example and solution paths, printed pages, and exact output. For ch03/ex_03_02.py run python -m ch03.ex_03_02. Try the change before opening the matching solve file. The tests run all 96 scripts in separate processes. Use python -m pytest -q test_desk.py -k race for the two-writer trials.

## Explore in a browser

Run python demo.py and visit http://127.0.0.1:5050/ in a browser on the same machine. Enter a fictional name and submit. Refresh the receipt and check /api/workshops/W17 in that browser. Stop with Ctrl+C and restart to reset. Open a new form after restarting. The old session and form token no longer apply.

The local demo selects Ada for every browser. Use the chapter scripts for distinct visitors. The demo has a temporary database and no real login. Keep it on loopback. Use fictional data only. Never deploy this teaching server.

## Follow the application

| Chapters | Starting point | Question |
|---|---|---|
| [01](ch01) · [02](ch02) · [03](ch03) · [04](ch04) | create_app and TEMPLATES | How does a request become HTML? |
| [05](ch05) · [06](ch06) · [07](ch07) · [08](ch08) | FORM, Visitor and Desk | What belongs to a session? |
| [09](ch09) · [10](ch10) · [11](ch11) · [12](ch12) | CLAIM, book and public | What is true after a commit? |
| [13](ch13) · [14](ch14) · [15](ch15) · [16](ch16) | reserve, overlap and demo.py | Does a second client see the right result? |

The catalog has two static titles for rendering exercises. W17 is the only bookable workshop. A temporary local file is shared by separate connections inside each workshop context. A barrier lets two requests approach the write together without choosing a winner. The busy tests hold a lock deliberately. If a local writer times out, wait for it to finish and check for an existing receipt before retrying with the same visitor. Do not delete the database to clear a lock.

Copyright © 2026 Mohamed Farouk. See LICENSE.md for permitted uses. For corrections contact info@codesimplified.com with the page, filename, Python version and a minimal fictional example.
