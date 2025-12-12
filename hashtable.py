class HashTable:
    def __init__(self, capacity=40):

        # Initialize table with empty lists for package data
        self.table = [None] * capacity
        self.size = 0 # Monitor number of filled locations

    def _resize(self):

        # Store the old table
        old_table = self.table

        # Double the capacity
        new_capacity = len(old_table) * 2
        self.table = [None] * new_capacity
        self.size = 0  # Reset the number of filled locations

        # Re-Insert all the items from the old table
        for bucket in old_table:
            if bucket is not None:

                key = bucket[0]
                value =bucket[1]
                self.insert(key, value)

    def _create_hashkey(self, key):

        # Calculate bucket using modulo to ensure index is in range
        return int(key) % len(self.table)

    # Zybooks Chapter 6 Hashing
    # Section 6.3.4 "Insert with linear probing"
    def insert(self, key, attributes):

        # Check the loading of the table (size / capacity) and resize if > 70%
        if self.size / len(self.table) > 0.7:
            self._resize()

        bucket_index = self._create_hashkey(key)

        # Search for an empty bucket or matching key using Linear Probing.
        while self.table[bucket_index] is not None:

            if self.table[bucket_index][0] == key:
                self.table[bucket_index][1] = attributes
                return

            # If bucket already contains a package find next empty bucket. Wrap around at the end if necessary.
            bucket_index = (bucket_index + 1) % len(self.table)

        # When an empty location is found, insert the attributes.
        self.table[bucket_index] = [key, attributes]
        self.size += 1

    # Zybooks Chapter 6 Hashing
    # Section 6.3.8 "Search with linear probing"
    def lookup(self, key):

        bucket_index = self._create_hashkey(key)    # Calculate initial bucket index
        first_bucket = bucket_index                 # Placeholder for comparison to prevent infinite loop

        while self.table[bucket_index] is not None:

            if self.table[bucket_index][0] == key:
                return self.table[bucket_index][1]  # Return the attributes of the matching entry

            # Advance to the next position in the index
            bucket_index = (bucket_index + 1) % len(self.table)

            # Break loop if table is sized incorrectly and no empty locations exist
            if bucket_index == first_bucket:
                return None

        return None