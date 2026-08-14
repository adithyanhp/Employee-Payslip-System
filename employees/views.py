from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Employee, Payslip
from .forms import EmployeeForm, PayslipForm, RegisterForm
from .services import create_payslip
from .services import calculate_salary


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        return render(
            request,
            "employees/login.html",
            {
                "error": "Invalid username or password."
            }
        )

    return render(
        request,
        "employees/login.html"
    )

def register_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("login")

    else:

        form = RegisterForm()

    return render(
        request,
        "employees/register.html",
        {
            "form": form
        }
    )


def logout_view(request):

    logout(request)

    return redirect("login")



@login_required
def dashboard(request):         #view to display the dashboard with summary information
    return render(request, "employees/dashboard.html")


@login_required
def employee_list(request):         #view to display the list of all employees

    # employees = Employee.objects.all()
    employees = Employee.objects.all().order_by('employee_id')

    return render(
        request,
        "employees/employee_list.html",
        {"employees": employees}
    )

@login_required
def employee_create(request):       #view to create a new employee record

    if request.method == "POST":

        form = EmployeeForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("employee_list")

    else:

        form = EmployeeForm()

    return render(
        request,
        "employees/employee_form.html",
        {"form": form}
    )

@login_required
def employee_detail(request, employee_id):
    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    payslips = Payslip.objects.filter(
        employee=employee
    ).order_by("-year", "-month")

    return render(
        request,
        "employees/employee_detail.html",
        {
            "employee": employee,
            "payslips": payslips,
        }
    )


@login_required
def employee_update(request, employee_id):      #view to update the details of a specific employee

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            instance=employee
        )

        if form.is_valid():

            form.save()

            return redirect(
                "employee_detail",
                employee_id=employee.id
            )

    else:

        form = EmployeeForm(
            instance=employee       #pre-populate the form with the existing employee data
        )

    return render(
        request,
        "employees/employee_form.html",
        {"form": form}
    )

@login_required
def employee_delete(request, employee_id):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    if request.method == "POST":

        employee.delete()

        return redirect("employee_list")

    return render(
        request,
        "employees/employee_confirm_delete.html",
        {"employee": employee}
    )


@login_required
def payslip_create(request):

    if request.method == "POST":

        form = PayslipForm(request.POST)

        if form.is_valid():

            employee = form.cleaned_data["employee"]
            month = int(form.cleaned_data["month"])
            year = form.cleaned_data["year"]
            leave_days = form.cleaned_data["leave_days"]

            try:

                salary = calculate_salary(
                    employee,
                    leave_days,
                    month,
                    year
                )

            except ValueError as e:

                form.add_error(
                    "leave_days",
                    str(e)
                )

                return render(
                    request,
                    "employees/payslip_form.html",
                    {"form": form}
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

            return redirect(
                "payslip_detail",
                payslip.id
            )

    else:

        form = PayslipForm()

    return render(
        request,
        "employees/payslip_form.html",
        {"form": form}
    )

@login_required
def payslip_detail(request, payslip_id):

    payslip = get_object_or_404(
        Payslip,
        id=payslip_id
    )

    paid_days = (
        payslip.total_days
        - payslip.leave_days
    )

    return render(
        request,
        "employees/payslip_detail.html",
        {
            "payslip": payslip,
            "paid_days": paid_days,
        }
    )


@login_required
def payslip_list(request):

    payslips = Payslip.objects.select_related(
        "employee"
    ).order_by(
        "-year",
        "-month",
        "-generated_at"
    )

    return render(
        request,
        "employees/payslip_list.html",
        {
            "payslips": payslips
        }
    )


