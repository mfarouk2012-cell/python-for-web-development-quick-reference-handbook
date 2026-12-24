from desk import overlap, workshop

with workshop() as desk:
    codes = sorted(overlap(desk))
    seats, people = desk.state()
    print(codes)
    print(seats, len(people))
    assert codes == [303, 409]
    assert seats == 0 and len(people) == 1
