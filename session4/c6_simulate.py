from c1_orders import order_subtotal
from c4_explain import final_price
from c5_stock import INITIAL_STOCK, fulfil

def simulate_day(
    schedule: dict[int, list[list[str]]], stock: dict[str, int]
) -> None:
    print("CAFÉ LAMBDA — DAILY REPORT")
    print("=" * 42)

    total_orders = 0
    total_items = 0
    grand_revenue = 0.0

    for hour in sorted(schedule.keys()):
        hour_orders = schedule[hour]
        num_orders = len(hour_orders)
        hour_items = 0
        hour_revenue = 0.0

        for order in hour_orders:
            served, missed = fulfil(order, stock)
            hour_items = hour_items + len(served)
            sub = order_subtotal(served)
            gross = final_price(sub, "regular", hour)
            hour_revenue = round(hour_revenue + gross, 2)

        total_orders = total_orders + num_orders
        total_items = total_items + hour_items
        grand_revenue = round(grand_revenue + hour_revenue, 2)

        hh_tag = "  (happy hour)" if 15 <= hour <= 17 else ""
        print(
            f"{hour:02d}:00  orders={num_orders}  items={hour_items}  "
            f"revenue={hour_revenue:>6.2f} €{hh_tag}"
        )

    print("-" * 42)
    print(f"Total orders : {total_orders}")
    print(f"Total items  : {total_items}")

    stock_parts: list[str] = []
    for code, qty in stock.items():
        stock_parts.append(f"{code}={qty}")
    print(f"Stock left   : {', '.join(stock_parts)}")
    print(f"Gross revenue: {grand_revenue:.2f} €")


if __name__ == "__main__":
    SCHEDULE: dict[int, list[list[str]]] = {
        9: [["E1", "E1"], ["E2"], ["E1", "E1", "F2"]],
        10: [["E3", "F3"], ["T1"]],
        11: [["E1", "F1", "W2"], ["E2", "E2"]],
        12: [["F2", "F2", "W1"], ["E1", "E1", "E1", "F1"]],
        13: [["T2", "F1"]],
        14: [["E1", "W2"], ["F3"]],
        15: [["E2", "E2"], ["E1", "F1", "F1", "W2"]],
        16: [["E3", "E3", "F3"], ["E1", "F2"], ["T1", "W1"], ["F1", "W2"]],
        17: [["E1", "F1"]],
    }
    simulate_day(SCHEDULE, dict(INITIAL_STOCK))