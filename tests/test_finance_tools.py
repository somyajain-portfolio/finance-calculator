import math
import finance_tools as ft

def test_compound_interest():
    # 1000 at 5% for 2 years = 1102.5
    assert round(ft.compound_interest(1000, 5, 2), 2) == 1102.50

def test_loan_zero_rate_monthly():
    # 1200, 0% APR, 1 year => 12 * 100
    assert math.isclose(ft.loan_payment(1200, 0, 1), 100.0)

def test_savings_projection_no_interest():
    # 100/mo for 1 year at 0% => 1200
    assert ft.savings_projection(100, 0, 1) == 1200