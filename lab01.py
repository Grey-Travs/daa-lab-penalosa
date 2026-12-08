# ==============================================================================
# BSCS 2206L - Design and Analysis of Algorithms - Laboratory
# Laboratory Activity No. 1: Setup and First Algorithms
# Student: Travis Peñalosa
# ==============================================================================

import sys
import time


# ==============================================================================
# Part 1: Set up your programming environment (Test your setup)
# ==============================================================================
print("=== Part 1: Setup Test ===")
print("Python version:", sys.version.split()[0])
print("Hello, algorithms!")


# ==============================================================================
# Part 4: FindMax - find the bug, fix it, test the edge cases
# ==============================================================================
print("\n=== Part 4: FindMax ===")


# 4.1 Buggy version
def find_max_v1(A):
    max_val = 0
    for x in A:
        if x > max_val:
            max_val = x
    return max_val


print("4.1 Testing find_max_v1:")
v1_tests = [
    ("Normal", [4, 9, 2, 7]),
    ("Negatives", [-5, -2, -9]),
    ("One item", [5]),
    ("All the same", [3, 3, 3]),
    ("Sorted backwards", [4, 3, 2, 1]),
    ("Empty list", []),
]
for label, data in v1_tests:
    print(f"  {label} {data} -> {find_max_v1(data)}")


# 4.3 Fixed version
def find_max(A):
    if len(A) == 0:
        raise ValueError("find_max() needs at least one item")
    max_val = A[0]
    for i in range(1, len(A)):
        if A[i] > max_val:
            max_val = A[i]
    return max_val


# 4.4 Retest
print("4.4 Retesting fixed find_max:")
assert find_max([4, 9, 2, 7]) == 9
assert find_max([-5, -2, -9]) == -2
assert find_max([5]) == 5
assert find_max([3, 3, 3]) == 3
assert find_max([4, 3, 2, 1]) == 4

try:
    find_max([])
    assert False, "Expected ValueError for empty list"
except ValueError as e:
    print("  Empty list raised ValueError:", e)

print("  All tests passed!")


# ==============================================================================
# Part 5: Linear vs. binary search - count the checks
# ==============================================================================
print("\n=== Part 5: Linear vs. Binary Search ===")


# 5.1 Both searches with a counter
def linear_search(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return i, checks
    return -1, checks


def binary_search(A, key):
    low, high = 0, len(A) - 1
    checks = 0
    while low <= high:
        mid = (low + high) // 2
        checks += 1
        if A[mid] == key:
            return mid, checks
        elif key < A[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, checks


# 5.2 Test them first
print("5.2 Verification on [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]:")
A_sample = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
for key in [23, 2, 91, 40]:
    lin_idx, lin_chk = linear_search(A_sample, key)
    bin_idx, bin_chk = binary_search(A_sample, key)
    assert lin_idx == bin_idx
    print(f"  key={key}: index={lin_idx}, linear={lin_chk} checks, binary={bin_chk} checks")

# 5.3 Count the checks in the worst case
print("5.3 Worst-case checks:")
for n in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:
    A = list(range(n))
    _, lin = linear_search(A, n)
    _, bin_ = binary_search(A, n)
    print(f"  n={n:<9} | linear={lin:<9} | binary={bin_:<3} | ratio={lin / bin_:.2f}")


# ==============================================================================
# Part 6: Time it - steps vs. seconds
# ==============================================================================
print("\n=== Part 6: Time It (n = 1,000,000) ===")
n = 1_000_000
A = list(range(n))

for run in range(1, 4):
    start = time.perf_counter()
    linear_search(A, n)
    linear_time = time.perf_counter() - start

    start = time.perf_counter()
    binary_search(A, n)
    binary_time = time.perf_counter() - start

    print(f"  Run {run} -> Linear: {linear_time:.6f} s | Binary: {binary_time:.6f} s")
    if binary_time > 0:
        print(f"           Binary search was about {linear_time / binary_time:.0f} times faster")


# ==============================================================================
# Part 7: AI code review
# ==============================================================================
print("\n=== Part 7: AI-generated code ===")


def largest_number(nums):
    if not nums:
        return None
    largest = nums[0]
    for num in nums[1:]:
        if num > largest:
            largest = num
    return largest


for label, data in v1_tests:
    print(f"  {label} {data} -> {largest_number(data)}")