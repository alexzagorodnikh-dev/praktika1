class PhoneBook:
    def __init__(self, initial_capacity=8, load_factor=0.75):
        self.capacity = initial_capacity
        self.load_factor = load_factor
        self.size = 0
        self.table = [[] for _ in range(self.capacity)]

    def _hash(self, key: str) -> int:
        h = 0
        for ch in key:
            h = (h * 31 + ord(ch)) % self.capacity
        return h

    def _resize(self):
        old_table = self.table
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old_table:
            for name, phone in bucket:
                self.add(name, phone)

    def add(self, name: str, phone: str):
        if self.size / self.capacity >= self.load_factor:
            self._resize()
        idx = self._hash(name)
        for i, (n, _) in enumerate(self.table[idx]):
            if n == name:
                self.table[idx][i] = (name, phone)
                return
        self.table[idx].append((name, phone))
        self.size += 1

    def get(self, name: str) -> str:
        idx = self._hash(name)
        for n, phone in self.table[idx]:
            if n == name:
                return phone
        return "Contact not found"

    def delete(self, name: str) -> bool:
        idx = self._hash(name)
        for i, (n, _) in enumerate(self.table[idx]):
            if n == name:
                self.table[idx].pop(i)
                self.size -= 1
                return True
        return False

    def exists(self, name: str) -> bool:
        idx = self._hash(name)
        return any(n == name for n, _ in self.table[idx])

    def count(self) -> int:
        return self.size


pb = PhoneBook()
pb.add("Oleg", "+380991234567")
pb.add("Maria", "+380671234567")
pb.add("Ivan", "+380501234567")
pb.add("Anna", "+380631234567")

print("Get Maria:", pb.get("Maria"))
print("Exists Ivan:", pb.exists("Ivan"))
print("Total contacts:", pb.count())

pb.delete("Ivan")
print("After delete Ivan:", pb.get("Ivan"))
print("Total contacts:", pb.count())
