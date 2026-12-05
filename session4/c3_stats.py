from menu import MENU


def total_revenue(orders: list[list[str]]) -> float:
    total = 0.0
    for order in orders:
        for code in order:
            if code in MENU:
                total = total + MENU[code]["price"]
    return round(total, 2)


def items_sold(orders: list[list[str]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for order in orders:
        for code in order:
            if code in MENU:
                counts[code] = counts.get(code, 0) + 1
    return counts


def top_seller(orders: list[list[str]]) -> str | None:
    counts = items_sold(orders)
    if len(counts) == 0:
        return None

    best_code: str | None = None
    best_count = -1

    for code, count in counts.items():
        if count > best_count:
            best_count = count
            best_code = code
        elif count == best_count:
            if best_code is None or code < best_code:
                best_code = code

    return best_code


def revenue_by_category(orders: list[list[str]]) -> dict[str, float]:
    totals: dict[str, float] = {
        "coffee": 0.0,
        "tea": 0.0,
        "food": 0.0,
        "drink": 0.0,
    }
    for order in orders:
        for code in order:
            if code in MENU:
                item = MENU[code]
                category = item["category"]
                price = item["price"]
                totals[category] = round(totals[category] + price, 2)
    return totals