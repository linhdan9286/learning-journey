#Exercise 1: Reverse a string without using slicing [::-1].
# Example: "hello" -> "olleh"
def reverse_string(text: str) -> str:
    output = []
    for i in range(len(text)-1, -1, -1):
        output.append(text[i])
    return "".join(output)

assert reverse_string("hello") == "olleh", "reverse_string 1 incorrect"
assert reverse_string("") == "", "reverse_string 2 incorrect"
assert reverse_string("1") == "1", "reverse_string 3 incorrect"

# Exercise 2: Count how many times each word appears, case-insensitive.
# Example: "Python la Python" -> {"python": 2, "la": 1}
def word_frequency(text: str) -> dict[str, int]:
    words = text.lower().split()
    hashmap = {}
    for word in words:
        hashmap[word] = hashmap.get(word, 0) + 1
    return hashmap

assert word_frequency("Python is python ne") == {'python': 2, 'is': 1, 'ne': 1}, "word frequency 1 incorrect"
assert word_frequency("") == {}, "word frequency 2 incorrect"
assert word_frequency("Python") == {'python': 1}, "word frequency 3 incorrect"
assert word_frequency(" ") == {}, "word frequency 4 incorrect"
assert word_frequency(" Python") == {'python': 1}, "word frequency 5 incorrect"

# Exercise 3: Remove duplicate elements from a list while keeping the original order.
# Example: [3, 1, 3, 2, 1] -> [3, 1, 2]
def unique_element(nums: list[int]) -> list[int]:
    seen = set()
    output = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            output.append(num)
    return output

assert unique_element([3, 1, 3, 2, 1]) == [3, 1, 2], "unique_element 1 incorrect"
assert unique_element([]) == [], "unique_element 2 incorrect"
assert unique_element([1, 1]) == [1], "unique_element 3 incorrect"
assert unique_element([3]) == [3], "unique_element 4 incorrect"


# Exercise 4: Merge two dictionaries. If a key exists in both, add their values together.
# Example: {"a": 1, "b": 2} and {"b": 3, "c": 4} -> {"a": 1, "b": 5, "c": 4}
def combine_dict(dict1: dict[str, int], dict2: dict[str, int]) -> dict[str, int]:
    output = dict1.copy()
    for i in dict2:
        output[i] = output.get(i, 0) + dict2[i]

    return output

assert combine_dict({"a": 1, "b": 2}, {"b": 3, "c": 4} ) == {"a": 1, "b": 5, "c": 4}, "combine dict 1 incorrect"
assert combine_dict({"a": 1, "b": 2}, {} ) == {"a": 1, "b": 2}, "combine dict 2 incorrect"
assert combine_dict({}, {"b": 3, "c": 4} ) == {"b": 3, "c": 4}, "combine dict 3 incorrect"
assert combine_dict({}, {} ) == {}, "combine dict 1 incorrect"


# Exercise 5: Square the even numbers from 1 to 10 using a list comprehension.
# Example: -> [4, 16, 36, 64, 100]
def square_of_even_numbers() -> list[int]:
    return [i * i for i in range (1, 11) if i % 2 == 0]

assert square_of_even_numbers() == [4, 16, 36, 64, 100], "square_of_even_numbers incorrect"


# Exercise 6: Swap the keys and values of a dictionary using a dict comprehension.
# Example: {"a": 1, "b": 2} -> {1: "a", 2: "b"}
def reverse_dict(hashmap: dict) -> dict:
    return {value: key for key, value in hashmap.items()}

assert reverse_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}, "reverse dict 1 incorrect"
assert reverse_dict({}) == {}, "reverse dict 2 incorrect"



# Exercise 7: Find the common elements of two lists using a set. Return them sorted in ascending order.
# Example: [1, 2, 3, 4] and [3, 4, 5] -> [3, 4]
def intersection(list1: list[int], list2: list[int]) -> list[int]:
    return sorted(set(list1) & set(list2))

assert intersection([1, 2, 3, 4], [3, 4, 5]) == [3, 4], "intersection incorrect"
assert intersection([1, 2, 3, 4], [3, 4, 4, 5]) == [3, 4], "intersection incorrect"
assert intersection([1, 2, 3, 4], []) == [], "intersection incorrect"
assert intersection([-1, 5, -3], [5, -1, -3]) == [-3, -1, 5], "intersection incorrect"

# Another Solution
def intersection_comprehension(list1: list[int], list2: list[int]) -> list[int]:
    set1 = set(list1)
    return sorted({num for num in list2 if num in set1})


assert intersection_comprehension([1, 2, 3, 4], [3, 4, 5]) == [3, 4], "intersection incorrect"
assert intersection_comprehension([1, 2, 3, 4], [3, 4, 4, 5]) == [3, 4], "intersection incorrect"
assert intersection_comprehension([1, 2, 3, 4], []) == [], "intersection incorrect"
assert intersection_comprehension([-1, 5, -3], [5, -1, -3]) == [-3, -1, 5], "intersection incorrect"


# Exercise 8: Check whether a string is a palindrome, ignoring spaces and letter case.
# Example: "Ra ce car" -> True
def is_palindrome(s: str) -> bool:
    cleaned = "".join(s.lower().split())
    return cleaned == reverse_string(cleaned)

assert is_palindrome("Ra ce car"), "is_palindrome incorrect"
assert not is_palindrome("Ra cer car"), "is_palindrome incorrect"
assert is_palindrome("r"), "is_palindrome incorrect"
assert is_palindrome(""), "is_palindrome incorrect"


# Exercise 9: Group names by their first letter.
# Example: ["An", "Anh", "Binh", "Bao", "Cuong"] -> {"A": ["An", "Anh"], "B": ["Binh", "Bao"], "C": ["Cuong"]}
def group_people(people: list[str]) -> dict[str, list[str]]:
    output = {}
    for person in people:
        person = person.strip()
        
        if person:
            first_letter = person[0].upper()
            output[first_letter] = output.get(first_letter, [])
            output[first_letter].append(person)
    return output

assert group_people(["An", " Nguyen Anh", "Binh", "Bao", "Cuong"]) == {'A': ['An'], 'N': ['Nguyen Anh'], 'B': ['Binh', 'Bao'], 'C': ['Cuong']}, "group_people incorrect"
assert group_people(["An", "anh", "Binh", "Bao", "Cuong"]) == {'A': ['An', 'anh'], 'B': ['Binh', 'Bao'], 'C': ['Cuong']}, "group_people incorrect"
assert group_people(["An", " "]) == {'A': ['An']}, "group_people incorrect"
assert group_people([]) == {}, "group_people incorrect"


# Exercise 10: Calculate the total amount for each customer.
# Example: [("C01", 100), ("C02", 50), ("C01", 30)] -> {"C01": 130, "C02": 50}
def total_bills(orders: list[tuple[str,int]]) -> dict[str, int]:
    summary = {}
    for customer, amount in orders:
        summary[customer] = summary.get(customer, 0) + amount
    
    return summary

assert total_bills([("C01", 100), ("C02", 50), ("C01", 30)])== {'C01': 130, 'C02': 50}, "total_bills incorrect"
assert total_bills([("C01", 100), ("C01", 50), ("C01", 30)]) == {'C01': 180}, "total_bills incorrect"
assert total_bills([]) == {}, "total_bills incorrect"