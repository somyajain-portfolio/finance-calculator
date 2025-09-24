def compound_interest(principal: float, rate: float, years: int) -> float:
    """Calculates compound amount with annual compounding."""
    return principal * (1 + rate/100) ** years

def loan_payment(principal: float, annual_rate: float, years: int) -> float:
    """Monthly payment for a standard amortized loan."""
    n = years * 12
    r = (annual_rate/100) / 12
    if years <= 0:
        raise ValueError("years must be > 0")
    if r == 0:
        return principal / n
    return principal * (r * (1+r)**n) / ((1+r)**n - 1)

def savings_projection(monthly_save: float, rate: float, years: int) -> float:
    """Future value of monthly savings with monthly compounding."""
    if years < 0:
        raise ValueError("years must be >= 0")
    months = years * 12
    r = (rate/100) / 12
    fv = 0.0
    for _ in range(months):
        fv = (fv + monthly_save) * (1 + r)
    return fv