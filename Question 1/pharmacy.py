import time
import random
from medicine import Medicine
from hashtable import HashTable

# ── Preloaded sample data ──────────────────────────────────────
def load_sample_data(ht, array):
    samples = [
        Medicine("MED001", "Paracetamol", "Tablet", 2.50, 100),
        Medicine("MED002", "Amoxicillin", "Tablet", 8.00, 50),
        Medicine("MED003", "Cough Syrup", "Syrup", 12.00, 30),
        Medicine("MED004", "Vitamin C", "Supplement", 15.00, 200),
        Medicine("MED005", "Ibuprofen", "Tablet", 5.50, 80),
        Medicine("MED006", "Antacid", "Tablet", 3.00, 60),
        Medicine("MED007", "Iron Supplement", "Supplement", 18.00, 40),
        Medicine("MED008", "Cough Drops", "Supplement", 6.00, 90),
        Medicine("MED009", "Eye Drops", "Syrup", 22.00, 25),
        Medicine("MED010", "Antihistamine", "Tablet", 9.00, 70),
    ]
    for med in samples:
        ht.insert(med.medicine_id, med)
        array.append(med)

# Array Linear Search - O(n)
def search_array(array, key):
    for item in array:                  # Scan every element
        if item.medicine_id == key:
            return item
    return None

def performance_comparison(ht, array, test_keys=None):

    print("\n" + "=" * 65)
    print("  PERFORMANCE COMPARISON: Hash Table vs Array (Linear Search)")
    print("=" * 65)
    print(f"{'ID':<10} {'HT Time (ns)':>15} {'Array Time (ns)':>16} {'HT Result'}")
    print("-" * 65)

    REPEAT = 1000
    for key in test_keys:
        # Hash Table search
        start = time.time_ns()
        for _ in range(REPEAT):
            ht_result = ht.search(key)
        ht_time = time.time_ns() - start

        # Array linear search
        start = time.time_ns()
        for _ in range(REPEAT):
            arr_result = search_array(array, key)
        arr_time = time.time_ns() - start

        found = ht_result.name if ht_result else "Not Found"
        print(f"{key:<10} {ht_time:>15,} {arr_time:>16,} {found}")

    print("=" * 65)

def menu(ht, array):
    while True:
        print("\n" + "=" * 40)
        print("   PHARMACY INVENTORY SYSTEM")
        print("=" * 40)
        print("  1. Display All Medicines")
        print("  2. Search Medicine")
        print("  3. Insert Medicine")
        print("  4. Performance Comparison")
        print("  5. Exit")
        print("=" * 40)
        choice = input("Enter choice: ").strip()

        if choice == "1":
            ht.display()

        elif choice == "2":
            key = input("Enter Medicine ID to search: ").strip().upper()
            result = ht.search(key)
            if result:
                print(f"\nFound: {result}")
            else:
                print(f"\nMedicine '{key}' not found.")

        elif choice == "3":
            mid = input("Medicine ID: ").strip().upper()
            name = input("Name: ").strip()
            cat = input("Category (Tablet/Syrup/Supplement): ").strip()
            price = float(input("Price (RM): "))
            qty = int(input("Quantity: "))
            med = Medicine(mid, name, cat, price, qty)
            if ht.insert(mid, med):
                array.append(med)
                print("Medicine inserted successfully.")

        elif choice == "4":
            # EXPERIMENT 1: Small Scale (n=10)
            print("\n" + "=" * 65)
            print("  EXPERIMENT 1: Small Scale (n=10 Real Pharmacy Data)")
            print("=" * 65)
            print(f"{'ID':<10} {'HT Time (ns)':>15} {'Array Time (ns)':>16} {'HT Result'}")
            print("-" * 65)

            test_keys_small = ["MED001", "MED005", "MED010", "MED888", "MED999"]
            for key in test_keys_small:
                REPEAT = 1000
                start = time.time_ns()
                for _ in range(REPEAT): ht_res = ht.search(key)
                ht_time = time.time_ns() - start

                start = time.time_ns()
                for _ in range(REPEAT): arr_res = search_array(array, key)
                arr_time = time.time_ns() - start

                print(f"{key:<10} {ht_time:>15,} {arr_time:>16,} {ht_res.name if ht_res else 'Not Found'}")

            # EXPERIMENT 2: Large Scale (n=500 Auto-Generated)
            print("\n" + "=" * 65)
            print("  EXPERIMENT 2: Large Scale (n=500 Mock Pharmacy Data)")
            print("=" * 65)
            print(f"{'ID':<10} {'HT Time (ns)':>15} {'Array Time (ns)':>16} {'HT Result'}")
            print("-" * 65)

            # Create temporary large data structures
            ht_large = HashTable(size=997)  # Prime size comfortably larger than 500
            array_large = []

            # Auto populate 500 records
            for i in range(1, 501):
                mock_id = f"MED{i:03d}"
                med = Medicine(mock_id, f"Drug-{i}", "Tablet", 10.0, 50)
                ht_large.insert(mock_id, med)
                array_large.append(med)

            # Test a key at the front, middle, back, and non-existing
            test_keys_large = ["MED001", "MED250", "MED500", "MED888", "MED999"]
            for key in test_keys_large:
                REPEAT = 1000
                start = time.time_ns()
                for _ in range(REPEAT): ht_res = ht_large.search(key)
                ht_time = time.time_ns() - start

                start = time.time_ns()
                for _ in range(REPEAT): arr_res = search_array(array_large, key)
                arr_time = time.time_ns() - start

                print(f"{key:<10} {ht_time:>15,} {arr_time:>16,} {ht_res.name if ht_res else 'Not Found'}")
            print("=" * 65)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    ht = HashTable(size=13)
    array = []
    load_sample_data(ht, array)
    menu(ht, array)