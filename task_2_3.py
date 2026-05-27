def create_rating(students: list) -> list:
    data = [(name, sum(grades) / len(grades)) for name, grades in students]

    n = len(data)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if data[j][1] > data[max_idx][1]:
                max_idx = j
        data[i], data[max_idx] = data[max_idx], data[i]

    return data


students = [
    ("Oleg", [90, 85, 78, 92]),
    ("Maria", [95, 98, 100, 97]),
    ("Ivan", [60, 72, 68, 74]),
    ("Anna", [85, 88, 90, 85]),
    ("Petro", [95, 98, 97, 96]),
]

rating = create_rating(students)
print("Student rating:")
for i, (name, avg) in enumerate(rating, 1):
    print(f"{i}. {name} - {avg:.2f}")
