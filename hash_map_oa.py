# Name: Maria Shiena Garing
# OSU Email:
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 6/1/2026
# Description: This program implements a HashMap using open addressing with quadratic probing for collision resolution. The hash
#               table is stored in a DynamicArray, and each active key/value pair is stored directly as a HashEntry object.

from a6_include import (DynamicArray, HashEntry,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self, capacity: int, function) -> None:
        """
        Initialize new HashMap that uses
        quadratic probing for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(None)

        self._hash_function = function
        self._size = 0

    def __str__(self) -> str:
        """
        Override string method to provide more readable output
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = ''
        for i in range(self._buckets.length()):
            out += str(i) + ': ' + str(self._buckets[i]) + '\n'
        return out

    def _next_prime(self, capacity: int) -> int:
        """
        Increment from given number to find the closest prime number
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity % 2 == 0:
            capacity += 1

        while not self._is_prime(capacity):
            capacity += 2

        return capacity

    @staticmethod
    def _is_prime(capacity: int) -> bool:
        """
        Determine if given integer is a prime number and return boolean
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity == 2 or capacity == 3:
            return True

        if capacity == 1 or capacity % 2 == 0:
            return False

        factor = 3
        while factor ** 2 <= capacity:
            if capacity % factor == 0:
                return False
            factor += 2

        return True

    def get_size(self) -> int:
        """
        Return size of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._size

    def get_capacity(self) -> int:
        """
        Return capacity of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._capacity

    # ------------------------------------------------------------------ #

    def put(self, key: str, value: object) -> None:
        """
        Add or update a key/value pair.

        :param key: key associated with the stored value
        :param value: value to store or replace
        :return: None
        """
        # Resize if already half of the table is occupied
        if self.table_load() >= 0.5:
            self.resize_table(self._capacity * 2)

        # Compute starting index
        start_index = self._hash_function(key) % self._capacity

        # Track first tombstone found
        first_tombstone = None

        # Probe table until key or an open slot is found
        j = 0
        while j < self._capacity:
            index = (start_index + j ** 2) % self._capacity
            entry = self._buckets.get_at_index(index)

            # Insert into the first available slot or saved tombstone
            if entry is None:
                if first_tombstone is not None:
                    index = first_tombstone

                self._buckets.set_at_index(index, HashEntry(key, value))
                self._size += 1
                return

            # Save first tombstone as possible insertion point
            if entry.is_tombstone:
                if first_tombstone is None:
                    first_tombstone = index

            # Update value if matching key is found
            elif entry.key == key:
                entry.value = value
                return
            j += 1

        # Insert into saved tombstone if no None slot was found
        if first_tombstone is not None:
            self._buckets.set_at_index(first_tombstone, HashEntry(key, value))
            self._size += 1


    def resize_table(self, new_capacity: int) -> None:
        """
        Change the hash table capacity and rehash active entries.

        :param new_capacity: new capacity for table
        :return: None
        """
        # Do nothing if new capacity can't hold current entries
        if new_capacity < self._size:
            return

        # Make sure new capacity is prime
        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        # Save the old table
        old_buckets = self._buckets

        # Create a new empty table
        self._buckets = DynamicArray()
        self._capacity = new_capacity

        # Fill the new table with empty slots
        for _ in range(self._capacity):
            self._buckets.append(None)

        # Reset size
        self._size = 0

        # Scan old table and insert active entries
        for i in range(old_buckets.length()):
            entry = old_buckets.get_at_index(i)

            if entry is not None and not entry.is_tombstone:
                self.put(entry.key, entry.value)


    def table_load(self) -> float:
        """
        Return the current load factor of the hash map.

        :return: number of active entries divided by table capacity
        """
        return self._size / self._capacity

    def empty_buckets(self) -> int:
        """
        Count the number of empty buckets in the hash map.

        :return: number of empty buckets
        """
        empty_count = 0

        # Check each bucket in the hash table
        for i in range(self._buckets.length()):
            entry = self._buckets.get_at_index(i)

            # Increment count if None
            if entry is None:
                empty_count += 1

        return empty_count

    def get(self, key: str) -> object:
        """
        Return the value associated with the given key.

        :param key: key to search for
        :return: value associated with the given key, or None if key is not there
        """
        # Compute starting index
        start_index = self._hash_function(key) % self._capacity

        # Probe until key is found or reached empty slot
        j = 0
        while j < self._capacity:
            index = (start_index + j ** 2) % self._capacity
            entry = self._buckets.get_at_index(index)

            # Return None if key not found
            if entry is None:
                return None

            # Return value if matching key is found
            if not entry.is_tombstone and entry.key == key:
                return entry.value
            j += 1
        return None

    def contains_key(self, key: str) -> bool:
        """
        Check whether the hash map contains the given key.

        :param key: key to search for in the hash map
        :return: True if key exists, False otherwise
        """
        # Compute starting index
        start_index = self._hash_function(key) % self._capacity

        # Probe until key is found or reached empty slot
        j = 0
        while j < self._capacity:
            index = (start_index + j ** 2) % self._capacity
            entry = self._buckets.get_at_index(index)

            # Return False if key is not found
            if entry is None:
                return False

            # Return True if matching key is found
            if not entry.is_tombstone and entry.key == key:
                return True
            j += 1
        return False

    def remove(self, key: str) -> None:
        """
        Remove the key/value pair associated with the given key.

        :param key: key to remove
        :return: None
        """
        # Compute starting index
        start_index = self._hash_function(key) % self._capacity

        # Probe until key is found or reached empty slot
        j = 0
        while j < self._capacity:
            index = (start_index + j ** 2) % self._capacity
            entry = self._buckets.get_at_index(index)

            # Don't do anything if key is not found
            if entry is None:
                return

            # Mark matching active entry as removed
            if not entry.is_tombstone and entry.key == key:
                entry.is_tombstone = True
                self._size -= 1
                return
            j += 1


    def get_keys_and_values(self) -> DynamicArray:
        """
        Return all active key/value pairs stored in the hash map.

        :return: DynamicArray containing tuples of each key/value pair
        """
        # Store all active key/value pairs
        pairs = DynamicArray()

        #Check each bucket
        for i in range(self._buckets.length()):
            entry = self._buckets.get_at_index(i)

            # Add only active entries
            if entry is not None and not entry.is_tombstone:
                pairs.append((entry.key, entry.value))

        return pairs

    def clear(self) -> None:
        """
        Remove all key/value pairs from the hash map.

        :return: None
        """
        # Create new empty table
        self._buckets = DynamicArray()

        # Fill each bucket with None
        for _ in range(self._capacity):
            self._buckets.append(None)

        # Reset size
        self._size = 0

    def __iter__(self):
        """
        Initialize the iterator for the hash map.

        :return: hash map iterator
        """
        # Start iteration at first bucket
        self._index = 0
        return self

    def __next__(self):
        """
        Return the next active hash entry in the hash map.

        :return: next active hash entry object
        """
        # Search until active entry is found
        while self._index < self._capacity:
            entry = self._buckets.get_at_index(self._index)
            self._index += 1

            # Return only active entries
            if entry is not None and not entry.is_tombstone:
                return entry
        raise StopIteration


# ------------------- BASIC TESTING ---------------------------------------- #


if __name__ == "__main__":

    print('\nPDF - put example 1')
    print('-------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - put example 2')
    print('-------------------')
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - resize example 1')
    print('----------------------')
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))

    print('\nPDF - resize example 2')
    print('----------------------')
    m = HashMap(75, hash_function_2)
    keys = [i for i in range(25, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        if m.table_load() > 0.5:
            print(f'Check that the load factor is acceptable after the call to resize_table().\n'
                  f'Your load factor is {round(m.table_load(), 2)} and should be less than or equal to 0.5')

        m.put('some key', 'some value')
        result = m.contains_key('some key')
        m.remove('some key')

        for key in keys:
            # all inserted keys must be present
            result &= m.contains_key(str(key))
            # NOT inserted keys must be absent
            result &= not m.contains_key(str(key + 1))
        print(capacity, result, m.get_size(), m.get_capacity(), round(m.table_load(), 2))

    print('\nPDF - table_load example 1')
    print('--------------------------')
    m = HashMap(101, hash_function_1)
    print(round(m.table_load(), 2))
    m.put('key1', 10)
    print(round(m.table_load(), 2))
    m.put('key2', 20)
    print(round(m.table_load(), 2))
    m.put('key1', 30)
    print(round(m.table_load(), 2))

    print('\nPDF - table_load example 2')
    print('--------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(50):
        m.put('key' + str(i), i * 100)
        if i % 10 == 0:
            print(round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 1')
    print('-----------------------------')
    m = HashMap(101, hash_function_1)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 30)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key4', 40)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 2')
    print('-----------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('key' + str(i), i * 100)
        if i % 30 == 0:
            print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - get example 1')
    print('-------------------')
    m = HashMap(31, hash_function_1)
    print(m.get('key'))
    m.put('key1', 10)
    print(m.get('key1'))

    print('\nPDF - get example 2')
    print('-------------------')
    m = HashMap(151, hash_function_2)
    for i in range(200, 300, 7):
        m.put(str(i), i * 10)
    print(m.get_size(), m.get_capacity())
    for i in range(200, 300, 21):
        print(i, m.get(str(i)), m.get(str(i)) == i * 10)
        print(i + 1, m.get(str(i + 1)), m.get(str(i + 1)) == (i + 1) * 10)

    print('\nPDF - contains_key example 1')
    print('----------------------------')
    m = HashMap(11, hash_function_1)
    print(m.contains_key('key1'))
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key3', 30)
    print(m.contains_key('key1'))
    print(m.contains_key('key4'))
    print(m.contains_key('key2'))
    print(m.contains_key('key3'))
    m.remove('key3')
    print(m.contains_key('key3'))

    print('\nPDF - contains_key example 2')
    print('----------------------------')
    m = HashMap(79, hash_function_2)
    keys = [i for i in range(1, 1000, 20)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())
    result = True
    for key in keys:
        # all inserted keys must be present
        result &= m.contains_key(str(key))
        # NOT inserted keys must be absent
        result &= not m.contains_key(str(key + 1))
    print(result)

    print('\nPDF - remove example 1')
    print('----------------------')
    m = HashMap(53, hash_function_1)
    print(m.get('key1'))
    m.put('key1', 10)
    print(m.get('key1'))
    m.remove('key1')
    print(m.get('key1'))
    m.remove('key4')

    print('\nPDF - get_keys_and_values example 1')
    print('------------------------')
    m = HashMap(11, hash_function_2)
    for i in range(1, 6):
        m.put(str(i), str(i * 10))
    print(m.get_keys_and_values())

    m.resize_table(2)
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(12)
    print(m.get_keys_and_values())

    print('\nPDF - clear example 1')
    print('---------------------')
    m = HashMap(101, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key1', 30)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - clear example 2')
    print('---------------------')
    m = HashMap(53, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.get_size(), m.get_capacity())
    m.resize_table(100)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - __iter__(), __next__() example 1')
    print('---------------------')
    m = HashMap(10, hash_function_1)
    for i in range(5):
        m.put(str(i), str(i * 10))
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)

    print('\nPDF - __iter__(), __next__() example 2')
    print('---------------------')
    m = HashMap(10, hash_function_2)
    for i in range(5):
        m.put(str(i), str(i * 24))
    m.remove('0')
    m.remove('4')
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)
