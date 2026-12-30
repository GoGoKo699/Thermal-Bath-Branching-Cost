"""Locate the first feasible depth directly by adding full Gibbs layers."""

from math import log


def first_depth(epsilon, q):
    layer = 1.0
    weight = 0.0
    depth = 0
    previous = float("inf")
    while True:
        weight += layer
        depth += 1
        if layer / weight <= epsilon:
            assert previous > epsilon
            return depth
        previous = layer / weight
        layer *= q


eps = 1 / 100000
for offset in (0, 0.5, 1, 3):
    q = 1 - offset * eps
    depth = first_depth(eps, q)
    target = log(1 + offset) / offset if offset else 1
    assert abs(eps * depth - target) < 3 * eps
    print(f"Offset {offset:g}, depth {depth}, scaled {eps * depth:.5f}")
    if offset == 1:
        assert 0.69 < eps * depth < 0.70
print("OK")
