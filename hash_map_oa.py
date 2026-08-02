# Name: Jiazhang Hu
# OSU Email: hujiaz@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: Assignment 6
# Due Date: 2026/8/3
# Description: Implement of a Hash Map using open addressing
#              with quadratic probing for collision resolution.


from a6_include import (DynamicArray, HashEntry,
                        hash_function_1, hash_function_2, DynamicArrayException)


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
        Update a key/value pair in the hash map.

        :param key: the key of map
        :param value: the value of map
        """
        # if the current load factor is greater or equal to 0.5
        # double the table size
        if self.table_load() >= 0.5:
            self.resize_table(self._capacity * 2)

        # use hash function to compute value based on the key
        hash = self._hash_function(key)

        # assign the value to an index in the array
        index = hash % self._capacity

        # initialize j for quadratic probing
        j = 0

        # initialize a variable to save tombstone's index
        tombstone_index = None

        while True:
            # calculate the index to probe using quadratic probing
            i = (index + j ** 2) % self._capacity

            entry = self._buckets[i]

            # check if the index of array have an entry
            if entry is None:
                # if there is a tombstone with same key
                # replace the tombstone with new entry
                if tombstone_index is not None:
                    i = tombstone_index

                # add the entry and increase the size by 1
                self._buckets[i] = HashEntry(key, value)
                self._size += 1
                return

            # if an entry is existed and is a tombstone
            if entry.is_tombstone:
                # save its index for possible later replacement
                # use the first tombstone's index so that it can
                # possibly reduce probes for other methods
                if tombstone_index is None:
                    tombstone_index = i

            # if the entry's key is same as the given key
            # update the value of that key
            elif entry.key == key:
                entry.value = value
                return

            # increase j by 1 and continue probing
            j += 1


    def resize_table(self, new_capacity: int) -> None:
        """
        Resize the table based on given capacity.
        Rehash all non-tombstone hash links and insert to
        the new table.
        """
        # if new capacity is less than current number of
        # elements in the hash map, does nothing
        if new_capacity < self._size:
            return

        # ensure the new capacity is a prime number
        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        # resize the table
        new_bucket = DynamicArray()
        for _ in range(new_capacity):
            new_bucket.append(None)

        # export the old data
        old_bucket = self.get_keys_and_values()

        # use the new hash table and set new capacity and size
        self._buckets = new_bucket
        self._capacity = new_capacity
        self._size = 0

        # rehash the hash table links according to the new capacity
        for index in range(old_bucket.length()):
            # get key and value from tuples of the array
            key = old_bucket[index][0]
            value = old_bucket[index][1]

            # rehash based on new capacity
            hash = self._hash_function(key)
            index = hash % self._capacity

            # initialize j for quadratic probing
            j = 0
            inserted = False
            while not inserted:
                i  = (index + j ** 2) % self._capacity

                entry = self._buckets[i]
                if entry is None:
                    entry = HashEntry(key, value)
                    inserted = True
                    self._size += 1

                # increase j by 1 and continue probing
                j += 1

    def table_load(self) -> float:
        """
        Return the hash table's load factor

        :return: the load factor
        """
        # load factor = size / capacity
        return self._size / self._capacity

    def empty_buckets(self) -> int:
        """
        Return the number of empty buckets

        :return: the number of empty buckets
        """

        empty = 0

        # count the empty buckets
        for index in range(self._capacity):
            if self._buckets[index] is None:
                empty += 1

        return empty


    def get(self, key: str) -> object:
        """
        Return the value associated with the given key.
        Return None if the key is not found.

        :param key: the key to be found

        :return: the value of the given key
        """
        hash = self._hash_function(key)
        index = hash % self._capacity

        j = 0

        # limit the max probe equal to the table's capacity
        while j < self._capacity:
            # calculate the index to probe using quadratic probing
            i = (index + j ** 2) % self._capacity
            entry = self._buckets[i]

            # if it is an empty slot, the key is not in the hash map
            if entry is None:
                return None

            # if the slot is not empty, check if it is a tombstone and
            # if the key matches
            elif not entry.is_tombstone and entry.key == key:
                return entry.value

            # increase j by 1 and continue probing
            j += 1

        return None



    def contains_key(self, key: str) -> bool:
        """
        Return True if the given key is in the hash map. False otherwise.

        :param key: the key to be found

        :return: a boolean indicating whether the key is found or not
        """
        hash = self._hash_function(key)
        index = hash % self._capacity

        j = 0

        # limit the max probe equal to the table's capacity
        while j < self._capacity:
            # calculate the index to probe using quadratic probing
            i = (index + j ** 2) % self._capacity
            entry = self._buckets[i]

            # return False if the slot is empty
            if entry is None:
                return False

            # if the slot is not empty,
            # return True if it is not a tombstone and key matches
            elif not entry.is_tombstone and entry.key == key:
                return True

            # increase j by 1 and continue probing
            j += 1

        return False

    def remove(self, key: str) -> None:
        """
        Removes the given key and its value from the hash map.
        """
        hash = self._hash_function(key)
        index = hash % self._capacity

        # initialize j for quadratic probing
        j = 0

        # in worst case, every entry might be a tombstone
        # limit the max probe equal to the table's capacity
        while j < self._capacity:
            # calculate the index to probe using quadratic probing
            i = (index + j ** 2) % self._capacity
            entry = self._buckets[i]

            # if entry is no existed, does nothing
            if entry is None:
                return

            # if entry is not a tombstone and its key is same as the given one
            elif not entry.is_tombstone and entry.key == key:
                # remove the entry by setting it to be a tombstone
                entry.is_tombstone = True
                self._size -= 1
                return

            # increase j by 1 and continue probing
            j += 1


    def get_keys_and_values(self) -> DynamicArray:
        """
        Return a dynamic array that each index is formatted as a tuple.

        :return: a dynamic array
        """
        # create an empty array
        result = DynamicArray()

        for index in range(self._capacity):
            # if the slot is not empty
            entry = self._buckets[index]
            if entry is not None:
                # if the entry is not a tombstone
                if not entry.is_tombstone:
                    # append to the key/value pair to the result array
                    result.append((entry.key, entry.value))

        return result

    def clear(self) -> None:
        """
        Clear the contents of the hash map.
        """
        # create an empty dynamic array
        self._buckets = DynamicArray()

        # keep the table's capacity
        for _ in range(self._capacity):
            self._buckets.append(None)

         # reset size to 0
        self._size = 0

    def __iter__(self):
        """
        iterator in the same class
        """
        self._index = 0
        return self

    def __next__(self):
        """
        iterator in the same class
        """
        try:
            value = self._buckets[self._index]
        except DynamicArrayException:
            raise StopIteration
        self._index = self._index + 1
        return value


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
