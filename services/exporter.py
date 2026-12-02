from services.calculator import calculate_order_total

def generate_revenue_report(orders: list) -> dict:
    total_revenue = 0.0
    valid_orders_count = 0

    for order in orders:
        if order.get("status") != "completed":
            continue
        try:
            order_sum = calculate_order_total(order)
            total_revenue += order_sum
            valid_orders_count += 1
        except ValueError:
            continue

    average_check = (total_revenue / valid_orders_count) if valid_orders_count > 0 else 0.0

    return {
        "orders_processed": valid_orders_count,
        "total_revenue": round(total_revenue, 2),
        "average_check": round(average_check, 2)
    }
