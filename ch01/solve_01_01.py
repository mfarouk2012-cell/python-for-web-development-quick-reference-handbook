from desk import create_app
one = create_app()
two = one
print(one is two)
print(one.testing, two.testing)
