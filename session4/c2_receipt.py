from menu import MENU

def render_items(codes: list[str]) -> tuple[str, float]:
    lines: list[str] = []
    subtotal = 0.0

    for code in codes:
        if code in MENU:
            item = MENU[code]
            name = item["name"]
            price = item["price"]
            lines.append(f"{name:<20} {price:>6.2f} €")
            subtotal = subtotal + price

    block_text = "\n".join(lines)
    return block_text, round(subtotal, 2)


def format_change(change: float) -> str:
    cents = round(change * 100)
    denominations = [
        (5000, "50€"),
        (2000, "20€"),
        (1000, "10€"),
        (500, "5€"),
        (200, "2€"),
        (100, "1€"),
        (50, "50c"),
        (20, "20c"),
        (10, "10c"),
        (5, "5c"),
        (2, "2c"),
        (1, "1c"),
    ]
    lines: list[str] = []
    for value, label in denominations:
        count = cents // value
        if count > 0:
            lines.append(f"  {count} x {label}")
            cents = cents % value
    return "\n".join(lines)


def print_receipt(codes: list[str], customer: str, hour: int, paid: float) -> None:
    items_block, subtotal = render_items(codes)
    running = subtotal

    print("CAFÉ LAMBDA")
    print(f"2026-05-08 {hour:02d}:15")
    print("=" * 29)
    if items_block != "":
        print(items_block)
    print("-" * 29)
    print(f"{'Subtotal':<20} {subtotal:>6.2f} €")

    if customer == "student":
        discount = round(running * 0.10, 2)
        running = round(running - discount, 2)
        print(f"{'Student -10%':<20} {-discount:>6.2f} €")
    elif customer == "staff":
        discount = round(running * 0.25, 2)
        running = round(running - discount, 2)
        print(f"{'Staff -25%':<20} {-discount:>6.2f} €")

    if 15 <= hour <= 17:
        discount = round(running * 0.15, 2)
        running = round(running - discount, 2)
        print(f"{'Happy hour -15%':<20} {-discount:>6.2f} €")

    if running > 20.0:
        running = round(running - 2.00, 2)
        print(f"{'Big-spender':<20} {-2.00:>6.2f} €")

    vat = round(running * 0.19, 2)
    total = round(running + vat, 2)
    change = round(paid - total, 2)

    print(f"{'VAT 19%':<20} {vat:>6.2f} €")
    print("=" * 29)
    print(f"{'TOTAL':<20} {total:>6.2f} €")
    print(f"{'Paid':<20} {paid:>6.2f} €")
    print(f"{'Change':<20} {change:>6.2f} €")
    if change > 0:
        print(format_change(change))


if __name__ == "__main__":
    print_receipt(
        codes=["E1", "E1", "F1", "F1", "W2"],
        customer="student",
        hour=9,
        paid=20.00,
    )