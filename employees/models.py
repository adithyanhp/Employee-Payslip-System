import calendar

from django.db import models


class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    joining_date = models.DateField()

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    hra_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    da_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    other_allowance_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    esi_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    pf_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee_id} - {self.name}"


class Payslip(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    month = models.PositiveIntegerField()
    year = models.PositiveIntegerField()

    total_days = models.PositiveIntegerField()
    leave_days = models.PositiveIntegerField(default=0)

    adjusted_basic = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    hra = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    da = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    other_allowance = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gross_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    pf = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    esi = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_deductions = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    generated_at = models.DateTimeField(auto_now_add=True)

    @property
    def month_name(self):
        return calendar.month_name[self.month]

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "month", "year"],
                name="unique_employee_month_year"
            )
        ]


