# Employee Payslip Management System

A Django-based Employee Payslip Management System for managing employees, generating monthly payslips, calculating salaries, and maintaining payslip history.

## Features

- User authentication with Django's built-in authentication
- Dashboard for quick navigation
- Employee management
  - Add employees
  - View employee details
  - Edit employee details
  - Delete employees
- Configurable salary components
  - Basic salary
  - HRA percentage
  - DA percentage
  - Other allowance percentage
  - PF percentage
  - ESI percentage
- Monthly payslip generation
- Unpaid leave calculation
- Automatic salary calculation
- Payslip history
- Employee-wise payslip history
- Payslip detail page
- Browser-based print functionality
- Duplicate payslip protection for the same employee, month, and year
- Bootstrap 5 responsive interface

## Technology Stack

- Python
- Django
- PostgreSQL
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

## Project Structure

```text
Employee Payslip/
│
├── employees/
│   ├── migrations/
│   ├── templates/
│   │   └── employees/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── employee_list.html
│   │       ├── employee_form.html
│   │       ├── employee_detail.html
│   │       ├── employee_confirm_delete.html
│   │       ├── login.html
│   │       ├── payslip_list.html
│   │       ├── payslip_form.html
│   │       ├── payslip_detail.html
│   │       └── register.html
│   │
│   ├── forms.py
│   ├── models.py
│   ├── services.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Salary Calculation

The salary calculation logic is kept separately in:

```text
employees/services.py
```

The main function is:

```python
calculate_salary(employee, leave_days, month, year)
```

It calculates:

- Total days in the selected month
- Leave days
- Daily basic salary
- Leave deduction
- Adjusted basic salary
- HRA
- DA
- Other allowance
- Gross salary
- PF
- ESI
- Total deductions
- Net salary

### Calculation Rules

For a selected month:

```text
Daily Basic = Basic Salary / Total Days
Leave Deduction = Daily Basic × Leave Days
Adjusted Basic = Basic Salary - Leave Deduction
```

Allowances:

```text
HRA = Adjusted Basic × HRA %
DA = Adjusted Basic × DA %
Other Allowance = Adjusted Basic × Other Allowance %
```

Gross salary:

```text
Gross Salary =
Adjusted Basic
+ HRA
+ DA
+ Other Allowance
```

Deductions:

```text
PF = Adjusted Basic × PF %
ESI = Adjusted Basic × ESI %
```

Final calculation:

```text
Total Deductions = PF + ESI

Net Salary = Gross Salary - Total Deductions
```

> **Note:** The PF and ESI calculations in this project are configurable project rules. They are not intended to represent a complete statutory Indian payroll implementation. Real EPF/ESI calculations can involve eligibility conditions, wage ceilings, contribution rules, and other statutory requirements.

## Database

The project uses PostgreSQL.

Main models:

### Employee

Stores:

- Employee ID
- Name
- Designation
- Joining date
- Basic salary
- HRA percentage
- DA percentage
- Other allowance percentage
- PF percentage
- ESI percentage

### Payslip

Stores:

- Employee
- Month
- Year
- Total days
- Leave days
- Adjusted basic
- HRA
- DA
- Other allowance
- Gross salary
- PF
- ESI
- Total deductions
- Net salary
- Generated date

A database constraint prevents multiple payslips for the same employee and the same month/year.

```text
Employee + Month + Year = One Payslip
```

## Authentication

The application uses Django's built-in authentication system.

Protected areas include:

- Dashboard
- Employee management
- Payslip generation
- Payslip history
- Payslip details

Users must log in before accessing employee and salary information.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

### 3. Activate the virtual environment

PowerShell:

```powershell
.env\Scripts\Activate.ps1
```

Command Prompt:

```cmd
venv\Scriptsctivate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` does not exist yet:

```bash
pip freeze > requirements.txt
```

## PostgreSQL Configuration

Create a PostgreSQL database and configure the database settings in `settings.py`.

Example:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "employee_payslip",
        "USER": "postgres",
        "PASSWORD": "your_password",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

Do not commit real database passwords to GitHub.

For a production project, use environment variables.

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Create an Admin User

```bash
python manage.py createsuperuser
```

Follow the prompts to create the username and password.

## Run the Development Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Application Flow

```text
Login
  ↓
Dashboard
  ↓
Employee Management
  ↓
Add / Edit / View Employee
  ↓
Generate Payslip
  ↓
Select Employee + Month + Year + Leave Days
  ↓
Salary Calculation Service
  ↓
Payslip Saved
  ↓
Payslip Detail
  ↓
Payslip History
  ↓
Print
```

## Important URLs

| Feature | URL |
|---|---|
| Dashboard | `/` |
| Employees | `/employees/` |
| Add Employee | `/employees/add/` |
| Generate Payslip | `/payslips/generate/` |
| Payslip History | `/payslips/` |
| Login | `/login/` |
| Logout | `/logout/` |

## Example Salary Calculation

For an employee with:

```text
Basic Salary = ₹30,000
Month = August 2026
Total Days = 31
Leave Days = 2
HRA = 20%
DA = 10%
Other Allowance = 5%
PF = 12%
ESI = 0.75%
```

The service calculates the salary based on the configured percentages and unpaid leave deduction.

## GitHub Upload

After creating the project and testing it locally:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Before pushing, make sure sensitive files are excluded.

Example `.gitignore`:

```gitignore
venv/
__pycache__/
*.pyc
db.sqlite3
.env
.idea/
.vscode/
```

If using PostgreSQL, database credentials should never be committed to GitHub.

## Future Improvements

Possible future features include:

- PDF payslip generation
- Download payslip as PDF
- Employee search and filtering
- Payslip search by month/year
- Pagination
- Payroll reports
- Dashboard salary statistics
- Role-based permissions
- Email payslips to employees
- Automated monthly payroll
- Production deployment
- Environment-based configuration
- Better statutory PF/ESI rules
- Audit logging

## Disclaimer

This project is intended for learning, portfolio, and academic purposes. The payroll calculations are simplified and configurable and should not be treated as a replacement for professional payroll or statutory compliance software.

## License

This project can be used and modified for educational and portfolio purposes.
