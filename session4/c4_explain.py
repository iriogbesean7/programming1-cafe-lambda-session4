def is_student(running: float, customer: str, hour: int) -> bool:
    return customer == "student"


def apply_student(running: float, customer: str, hour: int) -> float:
    return round(running * 0.90, 2)


def is_staff(running: float, customer: str, hour: int) -> bool:
    return customer == "staff"


def apply_staff(running: float, customer: str, hour: int) -> float:
    return round(running * 0.75, 2)


def is_happy_hour(running: float, customer: str, hour: int) -> bool:
    return 15 <= hour <= 17


def apply_happy_hour(running: float, customer: str, hour: int) -> float:
    return round(running * 0.85, 2)


def is_big_spender(running: float, customer: str, hour: int) -> bool:
    return running > 20.0


def apply_big_spender(running: float, customer: str, hour: int) -> float:
    return round(running - 2.00, 2)


def format_line(label: str, delta: float, new_total: float) -> str:
    return f"{label}: -{delta:.2f} € -> {new_total:.2f} €"


STEPS = [
    ("Student discount (-10%)", is_student, apply_student),
    ("Staff discount (-25%)", is_staff, apply_staff),
    ("Happy hour (-15%)", is_happy_hour, apply_happy_hour),
    ("Big-spender bonus (-2.00 €)", is_big_spender, apply_big_spender),
]


def explain_price(subtotal: float, customer: str, hour: int) -> str:
    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    running = subtotal
    lines = [f"Subtotal: {subtotal:.2f} €"]

    for label, applies, apply in STEPS:
        if applies(running, customer, hour):
            new = apply(running, customer, hour)
            delta = round(running - new, 2)
            lines.append(format_line(label, delta, new))
            running = new

    vat = round(running * 0.19, 2)
    final = round(running + vat, 2)
    lines.append(f"VAT (+19%): +{vat:.2f} € -> {final:.2f} €")
    lines.append(f"FINAL: {final:.2f} €")
    return "\n".join(lines)


def final_price(subtotal: float, customer: str, hour: int) -> float:
    if subtotal == 0:
        return 0.0

    running = subtotal
    for label, applies, apply in STEPS:
        if applies(running, customer, hour):
            running = apply(running, customer, hour)

    vat = round(running * 0.19, 2)
    return round(running + vat, 2)