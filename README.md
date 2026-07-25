# EmployeeSalary

A simple command-line **Employee Payroll Management System** built with Python and MySQL. It lets you manage employee records, calculate salaries based on DA/HRA rates, and generate monthly paybills — all from a text-based menu.

## Features

- **Add Employee** – Add a new employee with details like name, designation, DOB, DOJ, mobile number, PAN, bank account, IFSC code, pay level, basic salary, transport allowance, HRA/NPS eligibility.
- **Remove Employee** – Delete an employee record by employee code (ECODE).
- **Promote Employee** – Update an employee's designation and increase their basic salary.
- **Display Employees** – View details of all employees in the system.
- **Search Employee** – Search by employee code (ECODE) or first name (ENAME).
- **Fix DA & HRA Rates** – Set the current Dearness Allowance (DA) and House Rent Allowance (HRA) percentages.
- **Show Current Rates** – View the currently applied DA and HRA rates.
- **Paybill Entry** – Generate and store a monthly salary bill for all employees based on days worked, allowances, and deductions.
- **Show Paybill** – View all generated paybill records.

## Tech Stack

- **Language:** Python
- **Database:** MySQL (via `mysql-connector-python`)
- **Interface:** Command-line (CLI)

## Project Structure

```
EmployeeSalary/
├── main.py              # Entry point with the CLI menu
├── payroll.py           # Payroll calculation logic
├── create table EMP.py  # Script to create the EMP (employee) table
├── create table PAY.py  # Script to create the PAY (paybill) table
├── create table S.py    # Script to create the SETTER (DA/HRA rates) table
└── templates/           # Supporting templates/resources
```

## Database Setup

The project uses a MySQL database named `payroll` with the following tables:

| Table    | Purpose                                      |
|----------|-----------------------------------------------|
| `EMP`    | Stores employee personal and salary details   |
| `PAY`    | Stores generated monthly paybill records      |
| `SETTER` | Stores current DA and HRA rate settings       |

Run the table creation scripts (`create table EMP.py`, `create table PAY.py`, `create table S.py`) before using the system for the first time.

## Getting Started

### Prerequisites

- Python 3.x
- MySQL Server
- `mysql-connector-python` package

```bash
pip install mysql-connector-python
```

### Configuration

Update the database connection credentials in the scripts to match your local MySQL setup:

```python
con = c.connect(host="localhost", user="root", passwd="your_password", database="payroll")
```

### Running the Application

1. Create the required database and tables:
   ```bash
   python "create table EMP.py"
   python "create table PAY.py"
   python "create table S.py"
   ```
2. Launch the application:
   ```bash
   python main.py
   ```
3. Follow the on-screen menu to add employees, manage records, and generate paybills.

## Menu Options

```
1  - Add Employee
2  - Remove Employee
3  - Promote Employee
4  - Display Employees
5  - Search (by ECODE or ENAME)
6  - Fix DA and HRA rates
7  - Show current DA and HRA rates
8  - Paybill entry
9  - Show paybill
10 - Exit
```

## License

This project currently has no license specified.

## Author

**Abhishek Sengar**
