from fractions import Fraction


x, y = Fraction(1), Fraction(0)
limit = Fraction(1, 3000)
threshold = 1 - limit * limit / 2
first = None
for n in range(1, 189):
    x, y = (x - 21 * y) / 8, (3 * x + y) / 8
    assert x * x + 7 * y * y == 1
    if y > 0 and 7 * y * y > threshold * threshold:
        first = n
        break
assert first == 188
print(f"PASS: {first} powers, {8 * first} elementary reflections; quarter-turn norm error < {limit}.")
