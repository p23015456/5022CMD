# factorial.py
# Question 3 - Factorial function, Multithreading vs Sequential comparison

import threading
import time

# PART 1
def factorial(n):
    if n == 0:            # Base case  – 1 primitive operation (comparison)
        return 1
    return n * factorial(n - 1)   # Recursive case – 1 multiplication + 1 call

# PART 2 – Multithreaded Experiment
results       = {}
thread_starts = {}
thread_ends   = {}
lock          = threading.Lock()   # Mutex to protect shared dict writes

def factorial_thread(n, thread_id):
    with lock:
        thread_starts[thread_id] = time.time_ns()   # Record start time

    result = factorial(n)

    with lock:
        thread_ends[thread_id]   = time.time_ns()   # Record end time
        results[thread_id]       = result


def run_multithreaded(targets):
    global results, thread_starts, thread_ends
    results, thread_starts, thread_ends = {}, {}, {}

    threads = []
    for n, tid in targets:
        t = threading.Thread(target=factorial_thread, args=(n, tid))
        threads.append(t)

    # Start all threads as close together as possible
    for t in threads:
        t.start()

    # Wait for all to complete
    for t in threads:
        t.join()

    t1 = min(thread_starts.values())   # Earliest start
    t2 = max(thread_ends.values())     # Latest end
    return t2 - t1                     # T = t2 - t1

# PART 3 – Sequential (no multithreading) Experiment
def run_sequential(targets):
    t_start = time.time_ns()
    for n, _ in targets:
        factorial(n)
    t_end = time.time_ns()
    return t_end - t_start

# PART 4 – 10-Round Experiment + Results Display
def run_experiment():
    ROUNDS = 10

    experimental_targets = [(50, "Thread-A"), (100, "Thread-B"), (200, "Thread-C")]

    mt_times  = []
    seq_times = []

    print("\n  " + "═" * 68)
    print("   EXPERIMENT: Multithreaded vs Sequential Factorial")
    print(f"   Target Sizes: {[n for n, _ in experimental_targets]}")
    print("  " + "═" * 68)

    # Multithreaded rounds
    print(f"\n  [ MULTITHREADED – {ROUNDS} Rounds ]")
    print(f"  {'Round':<8} {'T (nanoseconds)':>20}")
    print("  " + "-" * 50)

    for r in range(1, ROUNDS + 1):
        t = run_multithreaded(experimental_targets)
        mt_times.append(t)
        print(f"  {r:<8} {t:>20,}  ns")

    mt_avg = sum(mt_times) // ROUNDS
    print("  " + "-" * 50)
    print(f"  {'TOTAL':<8} {sum(mt_times):>20,}  ns")
    print(f"  {'AVERAGE':<8} {mt_avg:>20,}  ns")

    # Sequential rounds
    print(f"\n  [ SEQUENTIAL (no multithreading) – {ROUNDS} Rounds ]")
    print(f"  {'Round':<8} {'T (nanoseconds)':>20}")
    print("  " + "-" * 50)

    for r in range(1, ROUNDS + 1):
        t = run_sequential(experimental_targets)
        seq_times.append(t)
        print(f"  {r:<8} {t:>20,}  ns")

    seq_avg = sum(seq_times) // ROUNDS
    print("  " + "-" * 50)
    print(f"  {'TOTAL':<8} {sum(seq_times):>20,}  ns")
    print(f"  {'AVERAGE':<8} {seq_avg:>20,}  ns")

    # Summary comparison matrix
    print(f"\n  [ SUMMARY – Round-by-Round Comparison ]")
    print(f"  {'Round':<8} {'Multithreaded (ns)':>22} {'Sequential (ns)':>18} {'Faster':>10}")
    print("  " + "-" * 62)
    for r in range(ROUNDS):
        faster = "MT" if mt_times[r] <= seq_times[r] else "Sequential"
        print(f"  {r + 1:<8} {mt_times[r]:>22,} {seq_times[r]:>18,} {faster:>10}")
    print("  " + "-" * 62)
    faster_avg = "MT" if mt_avg <= seq_avg else "Sequential"
    print(f"  {'AVERAGE':<8} {mt_avg:>22,} {seq_avg:>18,} {faster_avg:>10}")

    input("\n  Press Enter to return to menu...")

# MENU
def menu():
    while True:
        print("\n  " + "=" * 48)
        print("   CONCURRENT PROGRAMMING – Question 3")
        print("  " + "=" * 48)
        print("    1.  Show factorial function + Big-O")
        print("    2.  Run 10-round experiment (MT vs Sequential)")
        print("    3.  Exit")
        print("  " + "=" * 48)
        choice = input("  Enter choice: ").strip()

        if choice == "1":
            show_factorial_info()
        elif choice == "2":
            run_experiment()
        elif choice == "3":
            print("  Goodbye!")
            break
        else:
            print("  [!] Invalid choice.")


def show_factorial_info():
    print("""
  ═══════════════════════════════════════════════════════════
  FACTORIAL FUNCTION – Code & Big-O Analysis
  ═══════════════════════════════════════════════════════════
  Time Complexity: O(n)
  The function makes exactly n recursive calls, each processing
  a uniform amount of constant execution steps.
    
  def factorial(n):
      if n == 0:                    # 1 primitive op (comparison)
          return 1                  # 1 primitive op (return)
      return n * factorial(n - 1)  # 2 ops (multiply + subtract) + recursive call

  Big-O Derivation:
    Let T(n) = number of primitive operations for factorial(n)

    T(0) = 2                     ← base case: 1 compare + 1 return
    T(n) = 4 + T(n-1)            ← 4 ops + one recursive call

    Expanding the recurrence:
      T(n) = 4 + T(n-1)
           = 4 + 4 + T(n-2)
           = 4 + 4 + 4 + T(n-3)
           = 4n + T(0)
           = 4n + 2

    Dominant term: 4n  →  Big-O: O(n)

  Time Complexity: O(n)
    The function makes exactly n recursive calls, each doing a
    constant amount of work. As n doubles, the time doubles.

  Verification:
    factorial(50)  → 50 recursive calls
    factorial(100) → 100 recursive calls
    factorial(200) → 200 recursive calls
  ═══════════════════════════════════════════════════════════
""")
    input("  Press Enter to return to menu...")

if __name__ == "__main__":
    menu()