from menu import MENU


def order_subtotal(codes: list[str]) -> float:
    total = 0.0
    for code in codes:
        if code in MENU:
            total = total + MENU[code]["price"]
    return round(total, 2)


def order_total(codes: list[str]) -> float:
    sub = order_subtotal(codes)
    return round(sub * 1.19, 2)


def main() -> None:
    entered_codes: list[str] = []

    while True:
        code = input("Enter item code (blank to finish): ").strip()
        if code == "":
            break
        if code not in MENU:
            print(f"Warning: unknown code '{code}'")
        entered_codes.append(code)

    sub = order_subtotal(entered_codes)
    tot = order_total(entered_codes)
    print(f"Subtotal: {sub:.2f} €")
    print(f"Total:    {tot:.2f} €")


if __name__ == "__main__":
    main()