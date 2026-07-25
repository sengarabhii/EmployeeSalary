# EmployeeSalary

A web-based **Employee Payroll Management System** built with **Flask** and **MySQL**. It provides a secure, login-protected interface to manage employee records — adding, removing, promoting, searching, and displaying employees — through a browser instead of the command line.

## Features

- **User Authentication** – Register and log in with a hashed password (via `werkzeug.security`). Routes are protected with a `login_required` decorator.
- **Add Employee** – Add a new employee with details like name, designation, pay level, gender, DOB, DOJ, mobile number, PAN, bank account, IFSC code, basic salary, transport allowance, HRA, and NPS eligibility.
- **Display Employees** – View all employee records in a table.
- **Remove Employee** – Delete an employee record by employee code (ECODE).
- **Promote Employee** – Update an employee's designation and increase their basic salary.
- **Search Employee** – Search by employee code (ECODE) or first name (partial match supported).
- **Flash Messages** – User feedback (success/error/warning) shown via Flask's flash messaging system.

## Tech Stack

- **Backend:** Python, Flask
- **Database:** MySQL (via `mysql-connector-python`)
- **Security:** Werkzeug password hashing, Flask sessions
- **Frontend:** Jinja2 HTML templates

## Project Structure

```
EmployeeSalary/
├── main.py                      # Flask application entry point (routes & logic)
├── payroll.py                   # Payroll calculation logic
├── create table EMP.py          # Script to create the EMP (employee) table
├── create table PAY.py          # Script to create the PAY (paybill) table
├── create table S.py            # Script to create the SETTER (DA/HRA rates) table
└── templates/                   # HTML templates (Jinja2)
    ├── login.html
    ├── registration.html
    ├── home.html
    ├── index.html                # Add employee form
    ├── display_employees.html
    ├── remove_employee.html
    ├── promote_employee.html
    └── search_employee.html
```

## Routes

| Route                  | Method(s)  | Description                          | Auth Required |
|-------------------------|-----------|----------------------------------------|:---:|
| `/`                     | GET, POST | Login page                             | ❌ |
| `/register`              | GET, POST | User registration                      | ❌ |
| `/logout`                | GET       | Logs the user out                      | ✅ |
| `/home`                  | GET       | Dashboard/home page                    | ✅ |
| `/add`                   | GET, POST | Add a new employee                     | ✅ |
| `/display_employees`     | GET       | View all employees                     | ✅ |
| `/remove_employee`       | GET, POST | Remove an employee by ECODE            | ✅ |
| `/promote_employee`      | GET, POST | Promote employee & update salary       | ✅ |
| `/search_employee`       | GET, POST | Search employee by ECODE or name       | ✅ |

## Database Setup

The project uses a MySQL database named `payroll` with the following tables:

| Table    | Purpose                                      |
|----------|-----------------------------------------------|
| `users`  | Stores registered user credentials            |
| `EMP`    | Stores employee personal and salary details   |
| `PAY`    | Stores generated monthly paybill records      |
| `SETTER` | Stores current DA and HRA rate settings       |

Run the table creation scripts (`create table EMP.py`, `create table PAY.py`, `create table S.py`) before using the system for the first time. You'll also need a `users` table for authentication:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

## Getting Started

### Prerequisites

- Python 3.x
- MySQL Server
- Flask
- `mysql-connector-python`

```bash
pip install flask mysql-connector-python werkzeug
```

### Configuration

Update the database connection credentials in `main.py` to match your local MySQL setup:

```python
g.db = c.connect(
    host="localhost",
    user="root",
    passwd="your_password",   # move to env variable
    database="payroll"
)
```

> ⚠️ **Security note:** The current code has the database password hardcoded and uses a fresh `secrets.token_hex(16)` as the Flask secret key on every restart (which will invalidate existing sessions). For production use, load both from environment variables instead.

### Running the Application

1. Create the required database and tables:
   ```bash
   python "create table EMP.py"
   python "create table PAY.py"
   python "create table S.py"
   ```
   (Create the `users` table using the SQL above.)

2. Launch the Flask app:
   ```bash
   python main.py
   ```

3. Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

4. Register a new account, then log in to access the dashboard and manage employees.

## License

This project currently has no license specified.

## Author

**Abhishek Sengar**
