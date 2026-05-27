def merge_orders(web_orders: list, app_orders: list) -> list:
    result = []
    i, j = 0, 0

    while i < len(web_orders) and j < len(app_orders):
        if web_orders[i][0] <= app_orders[j][0]:
            result.append(web_orders[i])
            i += 1
        else:
            result.append(app_orders[j])
            j += 1

    while i < len(web_orders):
        result.append(web_orders[i])
        i += 1

    while j < len(app_orders):
        result.append(app_orders[j])
        j += 1

    return result


web_orders = [
    ("2026-01-02", "Laptop"),
    ("2026-01-05", "Monitor"),
    ("2026-01-09", "Keyboard"),
]
app_orders = [
    ("2026-01-01", "Phone"),
    ("2026-01-04", "Headphones"),
    ("2026-01-07", "Charger"),
    ("2026-01-10", "Case"),
]

merged = merge_orders(web_orders, app_orders)
print("Merged orders in chronological order:")
for date, item in merged:
    print(f"  {date}: {item}")
