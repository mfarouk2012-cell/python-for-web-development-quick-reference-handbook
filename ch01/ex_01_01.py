from desk import create_app
one = create_app()
two = create_app()
print(one is two)
print(one.testing, two.testing)
