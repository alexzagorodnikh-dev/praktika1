def search_dictionary(dictionary: list, word: str) -> str:
    left, right = 0, len(dictionary) - 1
    while left <= right:
        mid = (left + right) // 2
        mid_word = dictionary[mid][0]
        if mid_word == word:
            return dictionary[mid][1]
        elif mid_word < word:
            left = mid + 1
        else:
            right = mid - 1
    return "Word not found"


dictionary = sorted([
    ("apple", "яблуко"),
    ("cat", "кіт"),
    ("dog", "собака"),
    ("house", "будинок"),
    ("tree", "дерево"),
    ("water", "вода"),
], key=lambda x: x[0])

print(search_dictionary(dictionary, "dog"))
print(search_dictionary(dictionary, "tree"))
print(search_dictionary(dictionary, "bird"))
