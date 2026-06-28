# binarysearch.py - Binary Search (Divide and Conquer) on sorted Transaction list

def binary_search(arr, target_id, show_steps=False):
    """
    DIVIDE AND CONQUER – Binary Search
    ─────────────────────────────────────────────────────────
    PREREQUISITE : The array must be sorted by transaction_id.

    DIVIDE  : Find the middle element of the current search range.
    CONQUER : Compare target with middle; eliminate one half entirely.
    COMBINE : Return the found index, or -1 if not found.

    Time Complexity: O(log n) – search space halves each step.
    Space Complexity: O(log n) recursive stack  /  O(1) iterative.
    """
    return _binary_search_recursive(arr, target_id, 0, len(arr) - 1, show_steps, 1)


def _binary_search_recursive(arr, target_id, low, high, show_steps, step):
    # BASE CASE
    # Search space exhausted — target not in array
    if low > high:
        if show_steps:
            print(f"  Step {step}: Search space empty → NOT FOUND")
        return -1

    # DIVIDE
    mid = (low + high) // 2

    if show_steps:
        ids = [arr[i].transaction_id for i in range(low, high + 1)]
        print(f"  Step {step}: Search range [{low}..{high}]  →  middle index={mid}  "
              f"(mid ID={arr[mid].transaction_id})  |  Remaining: {ids}")

    # CONQUER
    if arr[mid].transaction_id == target_id:
        # Found at mid — no need to search further
        if show_steps:
            print(f"  Step {step}: FOUND '{target_id}' at index {mid} ✓")
        return mid

    elif target_id < arr[mid].transaction_id:
        # Target is smaller — search LEFT half (discard right)
        if show_steps:
            print(f"  Step {step}: '{target_id}' < '{arr[mid].transaction_id}' → search LEFT half")
        return _binary_search_recursive(arr, target_id, low, mid - 1, show_steps, step + 1)

    else:
        # Target is larger — search RIGHT half (discard left)
        if show_steps:
            print(f"  Step {step}: '{target_id}' > '{arr[mid].transaction_id}' → search RIGHT half")
        return _binary_search_recursive(arr, target_id, mid + 1, high, show_steps, step + 1)


def linear_search(arr, target_id):
    """
    Linear Search – O(n) – scans every element one by one.
    Used for performance comparison against Binary Search.
    """
    for i, txn in enumerate(arr):
        if txn.transaction_id == target_id:
            return i
    return -1