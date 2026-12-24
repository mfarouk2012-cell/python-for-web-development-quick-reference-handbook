from desk import overlap, workshop

with workshop(2) as desk:
    codes = sorted(overlap(desk))
    seats, people = desk.state()
    print(codes)
    print(seats, len(people))
    assert codes == [303, 303]
    assert seats == 0 and len(people) == 2 and len(set(people)) == 2
