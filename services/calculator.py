VAT_RATE = 0.20

def calculate_order_total(order: dict) -> float:
    items = order.get("items", [])
    if not items:
        raise ValueError("Заказ не содержит товаров")

    subtotal = 0.0
    for item in items:
        if item["price"] < 0 or item["qty"] <= 0:
            raise ValueError("Некорректная цена или количество товара")
        subtotal += item["price"] * item["qty"]

    if subtotal > 5000:
        subtotal = subtotal * 0.90

    total_with_vat = subtotal * (1 + VAT_RATE)
    return round(total_with_vat, 2)
