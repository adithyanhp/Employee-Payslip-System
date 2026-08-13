from calendar import monthrange
from decimal import Decimal, ROUND_HALF_UP

from .models import Payslip

#salary calculation functions

def money(value):
    """
    Round a value to 2 decimal places.
    """
    return Decimal(value).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_salary(employee, leave_days, month, year):
    """
    Calculate monthly salary for an employee.

    This uses the project's configurable percentage-based
    payroll rules for HRA, DA, other allowance, PF and ESI.
    """

    # 1. Determine number of days in the selected month
    total_days = monthrange(year, month)[1]

    # 2. Validate leave days
    if leave_days < 0:
        raise ValueError("Leave days cannot be negative.")

    if leave_days > total_days:
        raise ValueError(
            "Leave days cannot be greater than the total days in the month."
        )

    # 3. Calculate daily basic salary
    basic_salary = Decimal(employee.basic_salary)

    daily_basic = basic_salary / Decimal(total_days)
    daily_basic = money(daily_basic)

    # 4. Calculate unpaid leave deduction
    leave_deduction = daily_basic * Decimal(leave_days)
    leave_deduction = money(leave_deduction)

    # 5. Calculate adjusted basic salary
    adjusted_basic = basic_salary - leave_deduction
    adjusted_basic = money(adjusted_basic)

    # 6. Calculate HRA
    hra = adjusted_basic * (
        Decimal(employee.hra_percentage) / Decimal("100")
    )
    hra = money(hra)

    # 7. Calculate DA
    da = adjusted_basic * (
        Decimal(employee.da_percentage) / Decimal("100")
    )
    da = money(da)

    # 8. Calculate other allowance
    other_allowance = adjusted_basic * (
        Decimal(employee.other_allowance_percentage) / Decimal("100")
    )
    other_allowance = money(other_allowance)

    # 9. Calculate gross salary
    gross_salary = (
        adjusted_basic
        + hra
        + da
        + other_allowance
    )
    gross_salary = money(gross_salary)

    # 10. Calculate PF
    pf = adjusted_basic * (
        Decimal(employee.pf_percentage) / Decimal("100")
    )
    pf = money(pf)

    # 11. Calculate ESI
    esi = adjusted_basic * (
        Decimal(employee.esi_percentage) / Decimal("100")
    )
    esi = money(esi)

    # 12. Calculate total deductions
    total_deductions = pf + esi
    total_deductions = money(total_deductions)

    # 13. Calculate net salary
    net_salary = gross_salary - total_deductions
    net_salary = money(net_salary)

    return {
        "total_days": total_days,
        "leave_days": leave_days,
        "basic_salary": money(basic_salary),
        "daily_basic": daily_basic,
        "leave_deduction": leave_deduction,
        "adjusted_basic": adjusted_basic,
        "hra": hra,
        "da": da,
        "other_allowance": other_allowance,
        "gross_salary": gross_salary,
        "pf": pf,
        "esi": esi,
        "total_deductions": total_deductions,
        "net_salary": net_salary,
    }


def create_payslip(employee, leave_days, month, year):
    """
    Calculate salary and save the result as a Payslip.
    """

    salary = calculate_salary(
        employee=employee,
        leave_days=leave_days,
        month=month,
        year=year,
    )

    payslip = Payslip.objects.create(
        employee=employee,
        month=month,
        year=year,
        total_days=salary["total_days"],
        leave_days=salary["leave_days"],
        adjusted_basic=salary["adjusted_basic"],
        hra=salary["hra"],
        da=salary["da"],
        other_allowance=salary["other_allowance"],
        gross_salary=salary["gross_salary"],
        pf=salary["pf"],
        esi=salary["esi"],
        total_deductions=salary["total_deductions"],
        net_salary=salary["net_salary"],
    )

    return payslip
