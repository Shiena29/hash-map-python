# Name: Maria Shiena Garing
# OSU Email:
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 6/1/2026
# Description: This program implements a HashMap using separate chaining for collision resolution. The hash table is stored
#               in a DynamicArray, and each bucket contains a LinkedList of key/value pairs.
from pyparsing import empty

from a6_include import (DynamicArray, LinkedList,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self,
                 capacity: int = 11,
                 function: callable = hash_function_1) -> None:
        """
        Initialize new HashMap that uses
        separate chaining for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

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
        Increment from given number and the find the closest prime number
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
        Add or update a key/value pair in the hash map.

        :param key: key with the stored value
        :param value: value to store or replace
        :return: None
        """

        # If table is full, resize before adding new item
        if self.table_load() >= 1.0:
            self.resize_table(self.get_capacity() * 2)

        # Compute the bucket
        index = self._hash_function(key) % self._capacity

        # Get linked list bucket
        bucket = self._buckets.get_at_index(index)
        node = bucket.contains(key)

        # If key exists, update its value
        if node is not None:
            node.value = value
            return

        # If key was not found, insert  a new key/value node and increase size
        bucket.insert(key, value)
        self._size += 1




    def resize_table(self, new_capacity: int) -> None:
        """
        Change the hash table capacity and rehash existing entries.

        :param new_capacity: requested new number of buckets
        :return: None
        """
        # If new capacity is invalid, don't do anything
        if new_capacity < 1:
            return

        # Make sure new capacity is prime
        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        # Save old bucket and create new array
        old_buckets = self._buckets
        self._buckets = DynamicArray()

        # Update capacity
        self._capacity = new_capacity

        # Fill new table with empty LinkedList buckets
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

        # Reset size
        self._size = 0

        # Walk through each bucket in the old table
        for i in range(old_buckets.length()):
            bucket = old_buckets.get_at_index(i)

            # Reinsert the key/value pair into new table
            for node in bucket:
                self.put(node.key, node.value)


    def table_load(self) -> float:
        """
        Return the current load factor of the hash map.

        :return: number of stored entries divided by table capacity
        """
        return self._size / self._capacity


    def empty_buckets(self) -> int:
        """
        Count the number of buckets with no key/value pairs.

        :return: number of empty buckets in the table
        """
        empty_count = 0

        # Check each LinkedList bucket in the hash table
        for i in range(self._buckets.length()):
            bucket = self._buckets.get_at_index(i)

            # If no nodes, then empty
            if bucket.length() == 0:
                empty_count += 1

        return empty_count

    def get(self, key: str) -> object:
        """
        Return the value tied to the given key.

        :param key: key to search for
        :return: value associated with the key, or None if key is not there
        """
        # Compute bucket index
        index = self._hash_function(key) % self._capacity

        # Get the LinkedList bucket
        bucket = self._buckets.get_at_index(index)

        # Search bucket for a node with the matching key
        node = bucket.contains(key)

        # Return value if found, otherwise none
        if node is not None:
            return node.value

        return None

    def contains_key(self, key: str) -> bool:
        """
        Check whether the hash map contains the given key.

        :param key: key to search for
        :return: True if key exists, False otherwise
        """
        # Compute bucket index where key should be stored
        index = self._hash_function(key) % self._capacity

        # Get LinkedList bucket at that index
        bucket = self._buckets.get_at_index(index)

        # Search bucket for a node with matching key
        node = bucket.contains(key)

        # Return True if key is found, False otherwise
        if node is not None:
            return True
        return False

    def remove(self, key: str) -> None:
        """
        Remove key/value pair associated with the given key.

        :param key: key to remove
        :return: None
        """
        # Compute bucket index
        index = self._hash_function(key) % self._capacity

        # Get the LinkedList bucket at that index
        bucket = self._buckets.get_at_index(index)

        # Remove the node from bucket if key exists
        node_removed = bucket.remove(key)

        # Decrement size when key/value pair is removed
        if node_removed:
            self._size -= 1


    def get_keys_and_values(self) -> DynamicArray:
        """
        Return all key/value pairs stored in the hash map.

        :return: DynamicArray containing tuples of each key/value pair
        """
        # Store all key/value tuple pairs found in the hash map
        new_array = DynamicArray()

        # Check each LinkedList bucket in the table
        for i in range(self._buckets.length()):
            bucket = self._buckets.get_at_index(i)

            # Add each node's key/value pair to result array
            for node in bucket:
                new_array.append((node.key, node.value))

        return new_array


    def clear(self) -> None:
        """
        Remove all key/value pairs from hash map.

        :return: None
        """
        # Create a new empty table with the same capacity
        self._buckets = DynamicArray()

        # Fill each bucket with empty LinkedList
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

        # Reset size
        self._size = 0


def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    Find the mode value or values in a dynamic array.

    :param da: dynamic array containing string values
    :return: tuple with DynamicArray of modes and highest frequency
    """
    # Use a hash map to count how often each value appears
    map_data = HashMap()
    max_freq = 0

    # Count each value in the dynamic array
    for i in range(da.length()):
        value = da.get_at_index(i)

        # If value already exists, increment stored count
        if map_data.contains_key(value):
            freq = map_data.get(value) + 1
        else:
            freq = 1

        # Store new frequency for this value
        map_data.put(value, freq)

        # Track highest frequency seen so far
        if freq > max_freq:
            max_freq = freq

    # Store all values whose frequency equals max_freq
    modes = DynamicArray()
    pairs = map_data.get_keys_and_values()

    # Check each pair from hash map
    for i in range(pairs.length()):
        key, freq = pairs.get_at_index(i)

        if freq == max_freq:
            modes.append(key)

    return modes, max_freq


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
    keys = [i for i in range(1, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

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
    m = HashMap(53, hash_function_1)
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

    m.put('20', '200')
    m.remove('1')
    m.resize_table(2)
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

    print('\nPDF - find_mode example 1')
    print('-----------------------------')
    da = DynamicArray(['apple', 'apple', 'grape', 'melon', 'peach'])
    mode, frequency = find_mode(da)
    print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}')

    print('\nPDF - find_mode example 2')
    print('-----------------------------')
    test_cases = (
        ['Arch', 'Manjaro', 'Manjaro', 'Mint', 'Mint', 'Mint', 'Ubuntu', 'Ubuntu', 'Ubuntu'],
        ['one', 'two', 'three', 'four', 'five'],
        ['2', '4', '2', '6', '8', '4', '1', '3', '4', '5', '7', '3', '3', '2']
    )

    for case in test_cases:
        da = DynamicArray(case)
        mode, frequency = find_mode(da)
        print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}\n')
