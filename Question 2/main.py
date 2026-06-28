# main.py - Transaction Management System (Divide and Conquer)
# Question 2: Merge Sort + Binary Search

import time
import copy
from transaction  import Transaction
from mergesort   import merge_sort, reset_counter, recursive_call_count
from binarysearch import binary_search, linear_search
import mergesort as ms

# Dataset (15 records, initially UNSORTED)
TRANSACTIONS = [
    Transaction("TXN008", "Hassan Ali",      "Wireless Earbuds",   129.90, "2026-03-15"),
    Transaction("TXN003", "Mei Ling Tan",    "Running Shoes",      259.00, "2026-01-22"),
    Transaction("TXN012", "Raj Kumar",       "Vitamin Supplements", 78.50, "2026-05-30"),
    Transaction("TXN001", "Ahmad Farid",     "Laptop Stand",        85.00, "2026-01-05"),
    Transaction("TXN015", "Nurul Ain",       "Yoga Mat",            95.00, "2026-06-18"),
    Transaction("TXN006", "Siti Rahimah",    "Blender",            149.90, "2026-02-28"),
    Transaction("TXN010", "David Lim",       "Smart Watch",        499.00, "2026-04-10"),
    Transaction("TXN002", "Priya Nair",      "Skincare Set",       210.00, "2026-01-14"),
    Transaction("TXN013", "Zulaikha Yusof",  "Air Purifier",       380.00, "2026-06-02"),
    Transaction("TXN005", "Kevin Wong",      "USB-C Hub",           55.00, "2026-02-17"),
    Transaction("TXN009", "Fatimah Zahra",   "Cookware Set",       320.00, "2026-04-01"),
    Transaction("TXN014", "Chen Wei",        "Electric Toothbrush", 65.00, "2026-06-09"),
    Transaction("TXN004", "Amirah Ismail",   "Desk Lamp",           42.00, "2026-02-03"),
    Transaction("TXN011", "Lakshmi Devi",    "Coffee Maker",       199.00, "2026-04-22"),
    Transaction("TXN007", "Muhammad Hafiz",  "Backpack",           115.00, "2026-03-07"),
]

# Display helpers
def display_table(transactions, title="Transactions"):
    print(f"\n  {'─'*70}")
    print(f"  {title}")
    print(f"  {'─'*70}")
    print(f"  {'No.':<5} {'ID':<10} {'Customer':<20} {'Product':<22} {'Amount':>9}  {'Date'}")
    print(f"  {'─'*70}")
    for i, t in enumerate(transactions, 1):
        print(f"  {i:<5} {t.transaction_id:<10} {t.customer_name:<20} "
              f"{t.product_name:<22} RM{t.amount:>7.2f}  {t.transaction_date}")
    print(f"  {'─'*70}")
    print(f"  Total: {len(transactions)} records")

def divider(title=""):
    print(f"\n  {'═'*70}")
    if title:
        print(f"  {title}")
        print(f"  {'═'*70}")

# Feature 1: Display all transactions
def feature_display(transactions):
    display_table(transactions, "ALL TRANSACTIONS (current order)")

# Feature 2: Merge Sort
def feature_merge_sort(transactions, show_steps=False):
    divider("MERGE SORT  –  Divide and Conquer")

    print("\n  Before sorting:")
    display_table(transactions, "UNSORTED")

    ms.reset_counter()
    sorted_txns = merge_sort(copy.deepcopy(transactions), show_steps=show_steps)
    calls = ms.recursive_call_count

    print("\n  After sorting:")
    display_table(sorted_txns, "SORTED by Transaction ID (ascending)")
    print(f"\n  Total recursive calls made : {calls}")
    print(f"  Expected O(n log n) calls  : n={len(transactions)}, "
          f"log₂(n)≈{len(transactions).bit_length()-1}, "
          f"n×log₂(n)≈{len(transactions)*(len(transactions).bit_length()-1)}")
    return sorted_txns

# Feature 3: Binary Search
def feature_binary_search(sorted_txns):
    divider("BINARY SEARCH  –  Divide and Conquer")
    print("  NOTE: Array must be sorted before binary search is applied.\n")

    # Capture user input
    key = input("  Enter Transaction ID to search: ").strip().upper()
    print(f"\n  Looking for target key: '{key}'\n")

    # Search
    idx = binary_search(sorted_txns, key, show_steps=True)

    if idx != -1:
        print(f"\n  ✓ FOUND at index {idx}:")
        print(sorted_txns[idx])
    else:
        print(f"\n  ✗ NOT FOUND: '{key}' does not exist in the dataset.")

    print()

# Feature 4: Linear Search (for comparison)
def feature_linear_search(sorted_txns):
    divider("LINEAR SEARCH  –  (Comparison against Binary Search)")
    print("  Linear Search scans every element from index 0 until the key is found.\n")

    # Capture user input
    key = input("  Enter Transaction ID to search: ").strip().upper()
    print(f"  Searching for '{key}'...")

    # Execute search using the actual input variable
    idx = linear_search(sorted_txns, key)

    if idx != -1:
        print(f"\n  ✓ FOUND at index {idx}:")
        print(sorted_txns[idx])
    else:
        print(f"  ✗ NOT FOUND: '{key}'")

# Feature 5: Performance Comparison (Merge Sort vs Search algorithms)
def feature_performance(transactions, sorted_txns):
    divider("PERFORMANCE COMPARISON")
    REPEAT = 2000
    n = len(transactions)

    print(f"\n  Each operation repeated {REPEAT:,}× for measurable timing.\n")

    # Merge Sort timing
    t0 = time.time_ns()
    for _ in range(REPEAT):
        merge_sort(copy.deepcopy(transactions))
    ms_time = time.time_ns() - t0

    # Binary Search timing
    test_keys = [
        ("TXN001", "Existing – near start"),
        ("TXN008", "Existing – middle"),
        ("TXN015", "Existing – near end"),
        ("TXN099", "Non-existing key"),
        ("TXN050", "Non-existing key"),
    ]

    bs_times  = []
    lin_times = []

    for key, _ in test_keys:
        t0 = time.time_ns()
        for _ in range(REPEAT):
            binary_search(sorted_txns, key)
        bs_times.append(time.time_ns() - t0)

        t0 = time.time_ns()
        for _ in range(REPEAT):
            linear_search(sorted_txns, key)
        lin_times.append(time.time_ns() - t0)

    # Print results
    print(f"  ┌─────────────────────────────────────────────────────────────────────┐")
    print(f"  │  SORTING PERFORMANCE  (n = {n})                                      │")
    print(f"  ├─────────────────────────────────────────────────────────────────────┤")
    print(f"  │  Merge Sort  │  Total ({REPEAT:,}×): {ms_time:>12,} ns                     │")
    print(f"  │              │  Per sort:            {ms_time//REPEAT:>12,} ns                │")
    print(f"  │              │  Complexity: O(n log n) = O({n}×{n.bit_length()-1}) ≈ O({n*(n.bit_length()-1)})            │")
    print(f"  └─────────────────────────────────────────────────────────────────────┘")

    print(f"\n  ┌─────────────────────────────────────────────────────────────────────┐")
    print(f"  │  SEARCH PERFORMANCE  (each repeated {REPEAT:,}×)                         │")
    print(f"  ├──────────────┬──────────────────────┬──────────────────┬────────────┤")
    print(f"  │ {'Key':<12} │ {'Description':<20} │ {'Binary (ns)':>16} │ {'Linear (ns)':>10}│")
    print(f"  ├──────────────┼──────────────────────┼──────────────────┼────────────┤")
    for i, (key, label) in enumerate(test_keys):
        winner = "◀ BS" if bs_times[i] <= lin_times[i] else "◀ Lin"
        print(f"  │ {key:<12} │ {label:<20} │ {bs_times[i]:>16,} │ {lin_times[i]:>10,} │  {winner}")
    print(f"  ├──────────────┼──────────────────────┼──────────────────┼────────────┤")
    avg_bs  = sum(bs_times)  // len(bs_times)
    avg_lin = sum(lin_times) // len(lin_times)
    print(f"  │ {'AVERAGE':<12} │ {'':<20} │ {avg_bs:>16,} │ {avg_lin:>10,} │")
    print(f"  └──────────────┴──────────────────────┴──────────────────┴────────────┘")

    input("  Press Enter to return to menu...")

# Menu
def menu():
    transactions = list(TRANSACTIONS)   # Working copy (unsorted)
    sorted_txns  = None                 # Populated after sorting

    while True:
        print("\n  " + "=" * 50)
        print("     TRANSACTION MANAGEMENT SYSTEM")
        print("  " + "=" * 50)
        print("    1.  Display All Transactions")
        print("    2.  Sort Using Merge Sort")
        print("    3.  Search Using Binary Search")
        print("    4.  Search Using Linear Search (comparison)")
        print("    5.  Performance Comparison")
        print("    6.  Exit")
        print("  " + "=" * 50)
        choice = input("  Enter choice: ").strip()

        if choice == "1":
            feature_display(transactions)

        elif choice == "2":
            show = input("  Show recursive steps? (y/n): ").strip().lower() == "y"
            sorted_txns = feature_merge_sort(transactions, show_steps=show)

        elif choice == "3":
            if sorted_txns is None:
                print("\n  [!] Please sort the transactions first (Option 2).")
            else:
                feature_binary_search(sorted_txns)

        elif choice == "4":
            if sorted_txns is None:
                print("\n  [!] Please sort the transactions first (Option 2).")
            else:
                feature_linear_search(sorted_txns)

        elif choice == "5":
            if sorted_txns is None:
                print("\n  [!] Please sort the transactions first (Option 2).")
            else:
                feature_performance(transactions, sorted_txns)

        elif choice == "6":
            print("  Goodbye!")
            break

        else:
            print("  [!] Invalid choice. Please enter 1–6.")

# Entry Point
if __name__ == "__main__":
    menu()