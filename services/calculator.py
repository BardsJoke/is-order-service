VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    items = order.get("items", [])
    if not items:
        raise ValueError("Заказ не содержит товаров")

    subtotal = 0.0
    for item in items:
        if item["price"] < 0 or item["qty"] <= 0:
            raise ValueError("Некорректная цена или количество товара")
        subtotal += item["price"] * item["qty"]

    discount = 0.0
    if subtotal > 5000:
        discount += 0.10
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        discount += 0.15

    discounted_subtotal = subtotal * (1 - discount)
    total_with_vat = discounted_subtotal * (1 + VAT_RATE)
    return round(total_with_vat, 2)
