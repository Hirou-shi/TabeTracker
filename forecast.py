from datetime import date, timedelta

def date_when_is_over(quantity: float, consume_per_day: float, date_referencia: date) -> date | None:
    if consume_per_day <= 0:
        return None
    day = quantity / consume_per_day

    return date_referencia + timedelta(days=day)

def days_remaining(over_date: date | None, today: date) -> int | None:
    if over_date is None:
        return None
    return(over_date-today).days

def effecty_quantify(quantity: float, consume_per_day: float, reference_date: date, today: date) -> float:
    pass_days = max(0, (today - reference_date).days)
    remainig = quantity - consume_per_day * pass_days
    return max(0.0, remainig)
