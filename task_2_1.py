def find_product(products: list, target: str) -> int:
    for i in range(len(products)):
        if products[i] == target:
            return i + 1
    print("Product not found")
    return -1


products = ["laptop", "phone", "tablet", "headphones", "keyboard"]

target = "tablet"
result = find_product(products, target)
if result != -1:
    print(f"Product '{target}' found at position {result}")

target2 = "mouse"
find_product(products, target2)
