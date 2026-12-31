#(2)Develop a solution for a water distribution problem using the Water Jug Problem and state-space search. 
from collections import deque
def water_jug(cap1, cap2, target):
    queue = deque([(0, 0)])
    visited = set()
    while queue:
        a, b = queue.popleft()
        if (a, b) in visited:
            continue
        visited.add((a, b))
        print("Jug 1:", a, "Jug 2:", b)
        if a == target or b == target:
            print("Target amount reached!")
            return
        states = [
            (cap1, b),
            (a, cap2),
            (0, b),
            (a, 0),
            (a - min(a, cap2 - b), b + min(a, cap2 - b)),
            (a + min(b, cap1 - a), b - min(b, cap1 - a))
        ]
        for state in states:
            if state not in visited:
                queue.append(state)
    print("Solution not possible")
water_jug(4, 3, 2)
