"""Compare ordered pair choices with raw ladder amplitudes before integration."""
from itertools import product
from math import factorial, prod


def count_assignments(removals, creations, initial):
    if not removals:
        return 1
    (color, time), rest = removals[0], removals[1:]
    count = 0
    if initial[color]:
        remaining = list(initial)
        remaining[color] -= 1
        count += initial[color] * count_assignments(rest, creations, remaining)
    for j, start in creations:
        if j == color and start < time:
            count += count_assignments(rest, creations - {(j, start)}, initial)
    return count


tested = 0
for length in range(8):
    for word in product(range(4), repeat=length):
        removals = [(w // 2, t) for t, w in reversed(list(enumerate(word))) if w % 2]
        creations = {(w // 2, t) for t, w in enumerate(word) if w % 2 == 0}
        for m in product(range(3), repeat=2):
            count = count_assignments(removals, creations, m)
            n = list(m)
            amplitude_sq = 1
            for w in word:
                j = w // 2
                n[j] += 1 if w % 2 == 0 else -1
                amplitude_sq *= n[j] + (w % 2)
                if n[j] < 0:
                    assert amplitude_sq == 0 and count == 0
                    break
            else:
                assert amplitude_sq * prod(map(factorial, m)) == count**2 * prod(map(factorial, n))
            tested += 1
print(tested, "two-mode initial data and jump words passed")

