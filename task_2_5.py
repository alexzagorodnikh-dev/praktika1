import time


def climb_recursive(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_iterative(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    return prev1


print(f"{'n':<5} {'Recursive':>12} {'Iterative':>12} {'Time recursive':>18} {'Time iterative':>16}")
print("-" * 66)
for n in [10, 20, 30, 35]:
    t1 = time.perf_counter()
    r = climb_recursive(n)
    t1 = time.perf_counter() - t1

    t2 = time.perf_counter()
    it = climb_iterative(n)
    t2 = time.perf_counter() - t2

    print(f"{n:<5} {r:>12} {it:>12} {t1:>16.6f}s {t2:>14.6f}s")

print("\nConclusion: iterative O(n) is much faster than recursive O(2^n)")
