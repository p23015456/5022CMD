class HashTable:

    DELETED = "DELETED"   # Sentinel to distinguish deleted vs empty slots

    def __init__(self, size=13):
        self.size    = size
        self.buckets = [None] * self.size  # Fixed-size array – the hash table
        self.count   = 0

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        if self.count >= self.size:
            print("  [!] Hash table is full.")
            return False

        index = self._hash(key)

        for _ in range(self.size):          # Linear probe loop
            slot = self.buckets[index]
            if slot is None or slot == self.DELETED:
                self.buckets[index] = (key, value)
                self.count += 1
                return True
            if slot[0] == key:
                print(f"  [!] Key '{key}' already exists.")
                return False
            index = (index + 1) % self.size  # Move to next slot

        return False

    # Hash Table search - O(1) average case
    def search(self, key):
        index = self._hash(key)                # Compute index directly

        for _ in range(self.size):
            slot = self.buckets[index]
            if slot is None:
                return None                    # Key definitely not present
            if slot != self.DELETED and slot[0] == key:
                return slot[1]                 # Return the Medicine object
            index = (index + 1) % self.size    # Linear probe to next slot

        return None

    def remove(self, key):
        index = self._hash(key)

        for _ in range(self.size):
            slot = self.buckets[index]
            if slot is None:
                return False
            if slot != self.DELETED and slot[0] == key:
                self.buckets[index] = self.DELETED  # Lazy deletion
                self.count -= 1
                return True
            index = (index + 1) % self.size

        return False

    def display(self):
        # Collect only occupied slots, then sort by medicine_id ascending
        occupied = [
            slot for slot in self.buckets
            if slot is not None and slot != self.DELETED
        ]
        occupied.sort(key=lambda slot: slot[0])  # Sort by key (medicine_id)

        print(f"\n  {'No.':<5} {'ID':<10} {'Name':<20} {'Category':<12} {'Price':>8}  {'Qty':>5}")
        print("  " + "-" * 62)
        for i, slot in enumerate(occupied, start=1):
            m = slot[1]
            print(f"  {i:<5} {slot[0]:<10} {m.name:<20} {m.category:<12} RM{m.price:>6.2f}  {m.quantity:>5}")
        print(f"\n  Total records: {len(occupied)}")