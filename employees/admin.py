from django.contrib import admin
from .models import Employee, Payslip


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "employee_id",
        "name",
        "designation",
        "basic_salary",
    )

    search_fields = (
        "employee_id",
        "name",
    )


@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = (
        "employee",
        "month",
        "year",
        "gross_salary",
        "net_salary",
    )

    list_filter = (
        "month",
        "year",
    )

