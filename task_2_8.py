class Deque:
    def __init__(self):
        self._data = []

    def add_front(self, item):
        self._data.insert(0, item)

    def add_rear(self, item):
        self._data.append(item)

    def remove_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self._data.pop(0)

    def remove_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self._data.pop()

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)


def is_palindrome(phrase: str) -> bool:
    cleaned = [ch.lower() for ch in phrase if ch.isalpha()]
    dq = Deque()
    for ch in cleaned:
        dq.add_rear(ch)
    while len(dq) > 1:
        if dq.remove_front() != dq.remove_rear():
            return False
    return True


tests = [
    "racecar",
    "A man a plan a canal Panama",
    "hello",
    "Was it a car or a cat I saw",
    "python",
]

for phrase in tests:
    print(f"{'True' if is_palindrome(phrase) else 'False'}: '{phrase}'")
