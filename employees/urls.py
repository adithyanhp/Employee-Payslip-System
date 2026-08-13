from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "employees/",
        views.employee_list,
        name="employee_list"
    ),

    path(
        "employees/add/",
        views.employee_create,
        name="employee_create"
    ),

    path(
        "employees/<int:employee_id>/",
        views.employee_detail,
        name="employee_detail"
    ),

    path(
        "employees/<int:employee_id>/edit/",
        views.employee_update,
        name="employee_update"
    ),

    path(
        "employees/<int:employee_id>/delete/",
        views.employee_delete,
        name="employee_delete"
    ),

    path(
        "payslips/",
        views.payslip_list,
        name="payslip_list"
    ),

    path(
        "payslips/generate/",
        views.payslip_create,
        name="payslip_create"
    ),

    path(
        "payslips/<int:payslip_id>/",
        views.payslip_detail,
        name="payslip_detail"
    ),

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),


]
