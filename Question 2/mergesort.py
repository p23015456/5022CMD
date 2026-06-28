# mergesort.py - Merge Sort (Divide and Conquer) on Transaction list

# Global counter for recursive calls (optional advanced feature)
recursive_call_count = 0

def merge_sort(arr, show_steps=False, depth=0):

    global recursive_call_count
    recursive_call_count += 1

    # BASE CASE
    # A list of 0 or 1 element is already sorted — stop recursing
    if len(arr) <= 1:
        return arr

    # DIVIDE
    # Find the midpoint and split into left and right halves
    mid   = len(arr) // 2
    left  = arr[:mid]   # First half
    right = arr[mid:]   # Second half

    if show_steps:
        indent = "  " + "  " * depth
        ids = [t.transaction_id for t in arr]
        print(f"{indent}[DIVIDE]  {ids}  →  left: {[t.transaction_id for t in left]}  |  right: {[t.transaction_id for t in right]}")

    # CONQUER
    # Recursively sort each half
    left  = merge_sort(left,  show_steps, depth + 1)
    right = merge_sort(right, show_steps, depth + 1)

    # COMBINE
    # Merge the two sorted halves back into one sorted array
    merged = merge(left, right)

    if show_steps:
        print(f"{indent}[MERGE]   {[t.transaction_id for t in merged]}")

    return merged


def merge(left, right):
    result = []
    i = 0   # Pointer for left half
    j = 0   # Pointer for right half

    # Compare elements from both halves and pick the smaller one
    while i < len(left) and j < len(right):
        if left[i].transaction_id <= right[j].transaction_id:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements from either half
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def reset_counter():
    global recursive_call_count
    recursive_call_count = 0