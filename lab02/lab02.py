"""
BSCS 2206L - Design, Analysis and Algorithm Technologies - Lab
Week 2, Laboratory Activity No. 2: Benchmarking Basics: Watching Big-O Happen
Name: Travis Lloyd B. Penalosa
Date: December 12, 2026
"""

import time
import random
import matplotlib.pyplot as plt


# ==============================================================================
# PART 1: Build a fair timing function
# ==============================================================================
def time_it(func, *args, repeats=5):
    """Run func(*args) several times and return the fastest time in seconds."""
    best = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        func(*args)
        best = min(best, time.perf_counter() - start)
    return best


def run_part1():
    print("=" * 72)
    print("PART 1: Build a fair timing function")
    print("=" * 72)
    elapsed = time_it(sum, list(range(1_000_000)))
    print(f"Quick test - sum(range(1_000_000)) fastest of 5 runs: {elapsed:.6f} s\n")


# ==============================================================================
# PART 2: Generate test inputs
# ==============================================================================
def make_inputs(n, seed=42):
    """Generate random, sorted, and reversed lists of n unique integers."""
    random.seed(seed)
    rand = random.sample(range(n * 10), n)  # n different numbers
    return {
        "random": rand,
        "sorted": sorted(rand),
        "reversed": sorted(rand, reverse=True),
    }


def run_part2():
    print("=" * 72)
    print("PART 2: Generate test inputs (Checkpoint n = 10)")
    print("=" * 72)
    data = make_inputs(10)
    for name, A in data.items():
        print(f"{name:<10}: {A}")
    print()


# ==============================================================================
# PART 3: Count the operations
# ==============================================================================
def constant_ops(A):
    # Pattern: no loop -> Theta(1)
    count = 0
    x = A[0]
    count += 1
    return count


def log_ops(A):
    # Pattern 4: halving loop -> Theta(log n)
    count = 0
    i = len(A)
    while i > 1:
        i = i // 2
        count += 1
    return count


def linear_ops(A):
    # Pattern 1: single loop -> Theta(n)
    count = 0
    for x in A:
        count += 1
    return count


def nlogn_ops(A):
    # Loop with a doubling loop inside -> Theta(n log n)
    count = 0
    n = len(A)
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            count += 1
    return count


def quadratic_ops(A):
    # Pattern 2: nested loops (pairs) -> Theta(n^2)
    count = 0
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            count += 1
    return count


FUNCS = [constant_ops, log_ops, linear_ops, nlogn_ops, quadratic_ops]


def run_part3():
    print("=" * 72)
    print("PART 3: Count the operations")
    print("=" * 72)
    header = f"{'n':>8} | {'constant':>10} | {'log':>8} | {'linear':>10} | {'n log n':>12} | {'quadratic':>14}"
    print(header)
    print("-" * len(header))
    for n in [1000, 2000, 4000, 8000]:
        A = make_inputs(n)["random"]
        counts = [f(A) for f in FUNCS]
        print(f"{n:>8,d} | {counts[0]:>10,d} | {counts[1]:>8,d} | {counts[2]:>10,d} | {counts[3]:>12,d} | {counts[4]:>14,d}")
    print(f"\nFormula check n(n-1)/2 for n=1,000: {1000 * 999 // 2:,d}\n")


# ==============================================================================
# PART 4: Time it and run the doubling test
# ==============================================================================
def run_part4():
    print("=" * 72)
    print("PART 4: Time it and run the doubling test")
    print("=" * 72)
    header = f"{'n':>8} | {'constant':>10} | {'log':>10} | {'linear':>10} | {'n log n':>10} | {'quadratic':>10}"
    print("Raw fastest times (seconds):")
    print(header)
    print("-" * len(header))

    previous = None
    ratio_rows = []
    t_8000_quad = 0.0

    for n in [1000, 2000, 4000, 8000]:
        A = make_inputs(n)["random"]
        times = [time_it(f, A) for f in FUNCS]
        print(f"{n:>8,d} | {times[0]:>10.6f} | {times[1]:>10.6f} | {times[2]:>10.6f} | {times[3]:>10.6f} | {times[4]:>10.6f}")
        if previous is not None:
            ratios = [round(t / p, 2) for t, p in zip(times, previous)]
            ratio_rows.append((n // 2, n, ratios))
        previous = times
        if n == 8000:
            t_8000_quad = times[4]

    print("\nDoubling ratios T(2n) / T(n):")
    r_header = f"{'Ratio':<17} | {'constant':>10} | {'log':>10} | {'linear':>10} | {'n log n':>10} | {'quadratic':>10}"
    print(r_header)
    print("-" * len(r_header))
    for prev_n, curr_n, r in ratio_rows:
        label = f"T({curr_n:,d})/T({prev_n:,d})"
        print(f"{label:<17} | {r[0]:>10.2f} | {r[1]:>10.2f} | {r[2]:>10.2f} | {r[3]:>10.2f} | {r[4]:>10.2f}")

    # 4.2 Question 3: Predict and test quadratic_ops for n = 16,000
    last_quad_ratio = ratio_rows[-1][2][4]
    predicted_16k = t_8000_quad * last_quad_ratio
    print(f"\n4.2 Q3 - Predicted quadratic_ops at n=16,000 (~{last_quad_ratio:.2f}x): {predicted_16k:.4f} s")
    A_16k = make_inputs(16000)["random"]
    actual_16k = time_it(quadratic_ops, A_16k)
    print(f"4.2 Q3 - Actual quadratic_ops at n=16,000:    {actual_16k:.4f} s (ratio: {actual_16k / t_8000_quad:.2f})\n")


# ==============================================================================
# PART 5: Plot the growth
# ==============================================================================
def run_part5(show_plot=False):
    print("=" * 72)
    print("PART 5: Plot the growth (saving growth.png)")
    print("=" * 72)
    sizes = [1000, 2000, 4000, 8000]
    plt.figure(figsize=(8, 5))
    for f in FUNCS:
        counts = [f(make_inputs(n)["random"]) for n in sizes]
        plt.plot(sizes, counts, marker="o", label=f.__name__)

    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Input size n")
    plt.ylabel("Basic operations (log scale)")
    plt.title("Growth rates: lab02")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("growth.png", dpi=150)
    if show_plot:
        plt.show()
    plt.close()
    print("Saved chart to growth.png\n")


# ==============================================================================
# PART 6: Duplicate checker showdown
# ==============================================================================
def all_unique(A):
    # Version 1: nested loops -> Theta(n^2) worst case, Theta(1) space
    n = len(A)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if A[i] == A[j]:
                return False
    return True


def all_unique_ai(A):
    # Version 2: AI-written, hidden loop in slice + 'in' -> Theta(n^2) worst case
    for i in range(len(A)):
        if A[i] in A[i + 1:]:
            return False
    return True


def all_unique_set(A):
    # Version 3: uses a hash set -> Theta(n) worst case, Theta(n) space
    seen = set()
    for x in A:
        if x in seen:
            return False
        seen.add(x)
    return True


def run_part6():
    print("=" * 72)
    print("PART 6: Duplicate checker showdown")
    print("=" * 72)

    # 6.1 Test first
    test_cases = [([1, 2, 3], True), ([1, 2, 1], False), ([], True)]
    for arr, expected in test_cases:
        assert all_unique(arr) == expected
        assert all_unique_ai(arr) == expected
        assert all_unique_set(arr) == expected
    print("6.1 Sanity checks passed for [1, 2, 3], [1, 2, 1], and [].\n")

    # 6.2 Worst case timing
    header = (
        f"{'n':>6} | {'V1 time (s)':>11} | {'V1 Ratio':>8} | "
        f"{'V2 time (s)':>11} | {'V2 Ratio':>8} | {'V3 time (s)':>11} | {'V3 Ratio':>8}"
    )
    print("6.2 Worst-case timing (A = list(range(n))):")
    print(header)
    print("-" * len(header))

    prev_t1 = prev_t2 = prev_t3 = None
    for n in [1000, 2000, 4000, 8000]:
        A = list(range(n))
        t1 = time_it(all_unique, A, repeats=3)
        t2 = time_it(all_unique_ai, A, repeats=3)
        t3 = time_it(all_unique_set, A, repeats=5)

        r1 = f"{t1 / prev_t1:.2f}" if prev_t1 else "-"
        r2 = f"{t2 / prev_t2:.2f}" if prev_t2 else "-"
        r3 = f"{t3 / prev_t3:.2f}" if prev_t3 else "-"

        print(f"{n:>6,d} | {t1:>11.6f} | {r1:>8} | {t2:>11.6f} | {r2:>8} | {t3:>11.6f} | {r3:>8}")
        prev_t1, prev_t2, prev_t3 = t1, t2, t3

    # 6.3 Best case
    best_list = [7, 7] + list(range(100_000))
    b1 = time_it(all_unique, best_list)
    b2 = time_it(all_unique_ai, best_list)
    b3 = time_it(all_unique_set, best_list)
    print(f"\n6.3 Best case [7, 7] + list(range(100_000)):")
    print(f"    V1 (all_unique):     {b1:.8f} s")
    print(f"    V2 (all_unique_ai):  {b2:.8f} s")
    print(f"    V3 (all_unique_set): {b3:.8f} s\n")


# ==============================================================================
# PART 7: Best, worst, and average case
# ==============================================================================
def linear_search_count(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return checks
    return checks


def run_part7():
    print("=" * 72)
    print("PART 7: Best, worst, and average case (Linear Search, n = 1,000)")
    print("=" * 72)
    n = 1000
    A = list(range(n))
    random.seed(1)

    best = linear_search_count(A, 0)     # key is first
    worst = linear_search_count(A, -1)   # key is missing
    trials = [linear_search_count(A, random.randrange(n)) for _ in range(1000)]
    average = sum(trials) / len(trials)

    print(f"Best case checks    (predicted 1):          {best}")
    print(f"Worst case checks   (predicted 1,000):      {worst}")
    print(f"Average case checks (predicted ~500.5):     {average:.3f}\n")


if __name__ == "__main__":
    run_part1()
    run_part2()
    run_part3()
    run_part4()
    run_part5(show_plot=False)
    run_part6()
    run_part7()
