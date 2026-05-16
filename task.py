[11:23, 5/13/2026] Gaston:
def linear_search(arr, target):
    # Go through every element one by one
    for i in range(len(arr)):
        if arr[i] == target:
            return i      # found it, return position
    return -1             # not found

def binary_search(arr, target):
    # Array MUST be sorted. Cut search space in half each time.
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1   # target is in the right half
        else:
            high = mid - 1  # target is in the left half
    return -1

# ── SORTING ALGORITHMS ─────────────────────────────

def bubble_sort(arr…
[11:23, 5/13/2026] Gaston: def measure(func, *args):
    start = time.perf_counter()   # record start time
    func(*args)                   # run the algorithm
    end   = time.perf_counter()   # record end time
    return end - start            # return how long it took
[11:24, 5/13/2026] Gaston: SIZES = [100, 500, 1000, 2000, 5000, 10000]
RUNS  = 5       # run each test 5 times, then take the average

results = {}    # will store all measurements

for n in SIZES:
    print(f"Benchmarking n = {n} ...")

    # Generate the three input conditions
    rng          = random.Random(42)                          # fixed seed = reproducible
    random_list  = [rng.randint(0, n * 10) for _ in range(n)]
    sorted_list  = list(range(n))
    reverse_list = list(range(n, 0, -1))

    # Helper: run a function RUNS times and return the mean
    def avg(func, lst, tgt=None):
        if tgt is not None:
            return round(
                sum(measure(func, lst[:], tgt) for _ in range(RUNS)) / RUNS, 8)
        return round(
            sum(measure(func, lst[:])…
[11:24, 5/13/2026] Gaston: # ── PRINT TABLE ───────────────────────────────────
print("\n✓ Benchmark complete.\n")

header = f"{'Algorithm':<30}" + "".join(f"  n={n:<7}" for n in SIZES)
print(header)
print("-" * len(header))

keys = list(next(iter(results.values())).keys())
for k in keys:
    row = f"{k:<30}" + "".join(f"  {results[n][k]:.6f}" for n in SIZES)
    print(row)

# ── SAVE TO FILE ──────────────────────────────────
with open("benchmark_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nResults saved to benchmark_results.json")
[11:24, 5/13/2026] Gaston: import matplotlib.pyplot as plt

# ── GRAPH 1: Search Algorithms ────────────────────
plt.figure(figsize=(10, 5))
plt.plot(SIZES, [results[n]["linear_search"] for n in SIZES], 'o-', label="Linear Search O(n)")
plt.plot(SIZES, [results[n]["binary_search"] for n in SIZES], 's-', label="Binary Search O(log n)")
plt.xlabel("Input Size (n)")
plt.ylabel("Mean Runtime (seconds)")
plt.title("Search Algorithms: Runtime vs Input Size")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graph_search.png")
plt.show()
print("graph_search.png saved")

# ── GRAPH 2: Sorting Algorithms ───────────────────
plt.figure(figsize=(10, 5))
plt.plot(SIZES, [results[n]["bubble_sort"]           for n in SIZES], 'o-', label="Bubble Sort O(n²)")
plt.plot(SIZES, [results[n]["selection_sort"]        for n in SIZES], 's-', label="Selection Sort O(n²)")
plt.plot(SIZES, [results[n]["insertion_sort_random"] for n in SIZES], '^-', label="Insertion Sort O(n²)")
plt.plot(SIZES, [results[n]["merge_sort"]            for n in SIZES], 'D-', label="Merge Sort O(n log n)")
plt.plot(SIZES, [results[n]["quick_sort_random"]     for n in SIZES], 'v-', label="Quick Sort O(n log n)")
plt.xlabel("Input Size (n)")
plt.ylabel("Mean Runtime (seconds)")
plt.title("Sorting Algorithms: Runtime vs Input Size")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graph_sort.png")
plt.show()
print("graph_sort.png saved")