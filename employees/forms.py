import calendar
from datetime import date

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Employee, Payslip



class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            "employee_id",
            "name",
            "designation",
            "joining_date",
            "basic_salary",
            "hra_percentage",
            "da_percentage",
            "other_allowance_percentage",
            "esi_percentage",
            "pf_percentage",
        ]

        widgets = {
            "employee_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter employee ID",
                }
            ),

            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter employee name",
                }
            ),

            "designation": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter designation",
                }
            ),

            "joining_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),

            "basic_salary": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter basic salary",
                    "step": "0.01",
                }
            ),

            "hra_percentage": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "HRA percentage",
                    "step": "0.01",
                }
            ),

            "da_percentage": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "DA percentage",
                    "step": "0.01",
                }
            ),

            "other_allowance_percentage": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Other allowance percentage",
                    "step": "0.01",
                }
            ),

            "esi_percentage": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "ESI percentage",
                    "step": "0.01",
                }
            ),

            "pf_percentage": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "PF percentage",
                    "step": "0.01",
                }
            ),
        }


class PayslipForm(forms.Form):

    employee = forms.ModelChoiceField(
        queryset=Employee.objects.all(),
        empty_label="Select Employee",
        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )

    month = forms.ChoiceField(
        choices=[
            (1, "January"),
            (2, "February"),
            (3, "March"),
            (4, "April"),
            (5, "May"),
            (6, "June"),
            (7, "July"),
            (8, "August"),
            (9, "September"),
            (10, "October"),
            (11, "November"),
            (12, "December"),
        ],
        widget=forms.Select(
            attrs={
                "class": "form-select"
            }
        )
    )

    year = forms.IntegerField(
        min_value=2000,
        max_value=2100,
        initial=date.today().year,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    leave_days = forms.IntegerField(
        min_value=0,
        initial=0,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    def clean(self):
        cleaned_data = super().clean()

        employee = cleaned_data.get("employee")
        month = cleaned_data.get("month")
        year = cleaned_data.get("year")
        leave_days = cleaned_data.get("leave_days")

        # -----------------------------------------
        # Validate leave days
        # -----------------------------------------

        if month and year and leave_days is not None:

            total_days = calendar.monthrange(
                year,
                int(month)
            )[1]

            if leave_days > total_days:
                raise forms.ValidationError(
                    f"Leave days cannot be greater than {total_days} days."
                )

        # -----------------------------------------
        # Prevent duplicate payslip
        # -----------------------------------------

        if employee and month and year:

            if Payslip.objects.filter(
                employee=employee,
                month=int(month),
                year=year
            ).exists():

                raise forms.ValidationError(
                    "A payslip already exists for this employee "
                    "for the selected month and year."
                )

        return cleaned_data


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your email"
            }
        )
    )

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Choose a username"
        })

        self.fields["password1"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Create a password"
        })

        self.fields["password2"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Confirm your password"
        })

