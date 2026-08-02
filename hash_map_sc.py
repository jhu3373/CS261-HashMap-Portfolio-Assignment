# Name: Jiazhang Hu
# OSU Email: hujiaz@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: Assignment 6
# Due Date: 2026/8/3
# Description: Implement of a Hash Map using chaining
#              for collision resolution.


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
        Update a key/value pair in the hash map.

        :param key: the key of map
        :param value: the value of map
        """
        # if the current load factor is greater or equal to 1
        # double the table size
        if self.table_load() >= 1:
            self.resize_table(self._capacity * 2)

        # use hash function to compute value based on the key
        hash = self._hash_function(key)

        # assign the value to an index in the array
        index = hash % self._capacity

        # check if the key already existed in the linked list at given index
        node = self._buckets[index].contains(key)
        if node:
            # replace the value and size remains unchanged
            node.value = value
        else:
            # add the key/value pair to the linked list
            self._buckets[index].insert(key, value)
            # increase the size
            self._size += 1



    def resize_table(self, new_capacity: int) -> None:
        """
        Resize the table based on given capacity. Rehash the hash
        table links and insert existing key/value pairs.

        :param new_capacity: the new capacity
        """
        # if new capacity is less than 1, does nothing
        if new_capacity < 1:
            return

        # ensure the new capacity is a prime number
        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        # resize the table
        new_bucket = DynamicArray()
        for _ in range(new_capacity):
            new_bucket.append(LinkedList())

        # export the old data
        old_bucket = self.get_keys_and_values()

        # use the new table and set new capacity and new size
        self._buckets = new_bucket
        self._capacity = new_capacity
        self._size = 0

        # rehash the hash table links according to the new capacity
        for index in range(old_bucket.length()):
            # get key and value from tuples of the array
            key = old_bucket[index][0]
            value = old_bucket[index][1]

            # rehash
            hash = self._hash_function(key)
            index = hash % self._capacity

            # add the key/value pair to the linked list
            self._buckets[index].insert(key, value)
            # increase the size
            self._size += 1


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
        # if the table is empty, return the capacity of table
        if self._size == 0:
            return self._capacity

        # check each linked list
        # increase empty count if the linked list is empty
        empty = 0
        for index in range(self._capacity):
            if self._buckets[index].length() == 0:
                empty += 1

        return empty

    def get(self, key: str) -> object:
        """
        Return the key's value. Return none if the key is not found.

        :param key: the key to be found

        :return: the key's value
        """
        # use hash function to compute value based on the key
        hash = self._hash_function(key)

        # assign the value to an index in the array
        index = hash % self._capacity

        # try to find the key at the index
        node = self._buckets[index].contains(key)
        if node:
            return node.value
        else:
            return None


    def contains_key(self, key: str) -> bool:
        """
        Return True if the given key is in the hash map. Otherwise, return False.

        :param key: the key to be found

        :return: a boolean value
        """
        hash = self._hash_function(key)
        index = hash % self._capacity

        # try to find the key at the index
        node = self._buckets[index].contains(key)
        if node:
            return True
        else:
            return False


    def remove(self, key: str) -> None:
        """
        Removes the given key and its value from the hash map.

        :param key: the key to be removed
        """
        hash = self._hash_function(key)
        index = hash % self._capacity

        # try to remove the key and value at the given index
        # if the key is not in the hash map, does nothing
        if self._buckets[index].remove(key):
            # if a key/value pair is removed, decrease the size by 1
            self._size -= 1


    def get_keys_and_values(self) -> DynamicArray:
        """
        Return a dynamic array that each index is formatted as tuple.

        :return: a dynamic array
        """
        # create a dynamic array to contain all key/value pairs
        result = DynamicArray()

        for index in range(self._capacity):
            # if the linked list is not empty
            if self._buckets[index].length() != 0:
                # loop through the linked list's nodes and append key/value
                # pair to the result array
                for node in self._buckets[index]:
                    result.append((node.key, node.value))

        return result

    def clear(self) -> None:
        """
        Clear the contents of the hash map.
        """
        # create an empty dynamic array
        self._buckets = DynamicArray()

        # keep the table's capacity
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

        # reset size to 0
        self._size = 0


def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    Receives a dynamic array and turn a tuple containing the mode
    value(s) and the frequency of the mode value(s)

    :param da: the dynamic array

    :return: a tuple
    """
    # if you'd like to use a hash map,
    # use this instance of your Separate Chaining HashMap
    map = HashMap()

    # add the given array to the hash map, save count as value
    for index in range(da.length()):
        # check if the key already exists in hash table
        count = map.get(da[index])
        # if exists, get the value(count) and add 1
        if count:
            count += 1
            map.put(da[index], count)
        # if not exist, initialize the count with 1
        else:
            count = 1
            map.put(da[index], count)

    # export the key/value pair
    count_map = map.get_keys_and_values()

    # create an empty array to save mode
    mode = DynamicArray()
    max_freq = 0

    # if the hash table is empty, return an empty array
    # with frequency of 0
    if count_map.length() == 0:
        return mode, 0

    # loop through the count map
    for index in range(count_map.length()):
        key = count_map[index][0]
        count = count_map[index][1]

        # if the key's count is larger than current max frequency
        if count > max_freq:
            # reset the mode array
            mode = DynamicArray()
            mode.append(key)
            # update the max frequency
            max_freq = count

        # if the count is equal, add the key to the mode array
        elif count == max_freq:
            mode.append(key)

    return mode, max_freq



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
