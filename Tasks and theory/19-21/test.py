def f(s, p, end):
    if s >= 54 or p > end:
        return p % 2 == end % 2

    h = [f(s + 1, p + 1, end), f(s * 2, p + 1, end)]

    if p % 2 == end % 2:
        return any(h) # any - not win strategy, all win strategy
    else:
        return any(h)



print("19", [s for s in range(1, 53) if f(s, 0, 2)])
print("20", [s for s in range(1, 53) if f(s, 0, 3) and not (f(s, 0, 1))])
print("21", [s for s in range(1, 53) if f(s, 0, 2) or f(s, 0, 4)])