purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]

def total_revenue(purchases):
    return sum(p['price']*p['quantity'] for p in purchases)

def items_by_category(purchases):
    result = {}
    for p in purchases:
        category = p['category']
        item = p['item']
        result.setdefault(category, set()).add(item)
    return {cat: list(items) for cat, items in result.items()}

def expensive_purchases(purchases, min_price):
    return [p for p in purchases if p['price'] >= min_price]

def average_price_by_category(purchases):
    sums = {}
    counts = {}
    for p in purchases:
        cat = p["category"]
        price = p["price"]

        if cat not in sums:
            sums[cat] = 0
            counts[cat] = 0

        sums[cat] += price
        counts[cat] += 1

    return {cat: round(sums[cat] / counts[cat], 2) for cat in sums}

def most_frequent_category(purchases):
    quantities = {}
    for p in purchases:
        cat = p['category']
        quantities[cat] = quantities.get(cat, 0) + p['quantity']
    return max(quantities, key=quantities.get)

# === Отчёт ===
if __name__ == "__main__":
    print(f"Общая выручка: {total_revenue(purchases)}")
    print(f"Товары по категориям: {items_by_category(purchases)}")
    print(f"Покупки дороже 1.0: {expensive_purchases(purchases, 1.0)}")
    print(f"Средняя цена по категориям: {average_price_by_category(purchases)}")
    print(f"Категория с наибольшим количеством проданных товаров: {most_frequent_category(purchases)}")