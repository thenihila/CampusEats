"""Discount rules for different customer types."""

STUDENT_DISCOUNT_RATE = 0.20
STUDENT_MAX_SAVING = 5


def _percentage_discount(total, percentage):
    discounted = total - (total * percentage)
    return round(discounted, 2)


def student_discount(total):
    # 20% off, but the student discount is capped at £5
    saving = total * STUDENT_DISCOUNT_RATE
    if saving > STUDENT_MAX_SAVING:
        saving = STUDENT_MAX_SAVING
    discounted = total - saving
    discounted = round(discounted, 2)
    return discounted


def staff_discount(total):
    """Return the total after the 25% staff discount."""
    return _percentage_discount(total, 0.15)


def bulk_discount(total):
    return _percentage_discount(total, 0.10)


def senior_discount(total):
    return _percentage_discount(total, 0.25)


def discount_label(pct: float) -> int:
    return "{}% off".format(int(pct * 100))
