from flask import Flask, request, render_template, redirect, flash, url_for, session, g
import mysql.connector as c
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# ================= DATABASE CONNECTION =================
def get_db():
    if 'db' not in g:
        g.db = c.connect(
            host="localhost",
            user="root",
            passwd="Sengar@123",   # move to env variable later
            database="payroll"
        )
        g.cursor = g.db.cursor()
    return g.db, g.cursor

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db:
        db.close()

# ================= LOGIN REQUIRED DECORATOR =================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash("Please login first", "danger")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ================= LOGIN =================
@app.route('/', methods=['GET', 'POST'])
def login():
    db, cursor = get_db()

    if request.method == 'POST':
        username = request.form['username']
        password_input = request.form['password']

        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user[2], password_input):
            session['user'] = username
            flash("Login successful!", "success")
            return redirect(url_for('home'))
        else:
            flash("Invalid username or password", "danger")

    return render_template('login.html')

# ================= REGISTER =================
@app.route('/register', methods=['GET', 'POST'])
def register():
    db, cursor = get_db()

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for('register'))

        cursor.execute(
            "SELECT * FROM users WHERE username=%s OR email=%s",
            (username, email)
        )
        if cursor.fetchone():
            flash("Username or email already exists", "danger")
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)

        cursor.execute(
            "INSERT INTO users (username,email,password) VALUES (%s,%s,%s)",
            (username, email, hashed_password)
        )
        db.commit()

        flash("Registration successful! Please login.", "success")
        return redirect(url_for('login'))

    return render_template('registration.html')

# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully", "success")
    return redirect(url_for('login'))

# ================= HOME =================
@app.route('/home')
@login_required
def home():
    return render_template('home.html')

# ================= ADD EMPLOYEE =================
@app.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    db, cursor = get_db()

    if request.method == 'POST':
        data = (
            request.form['ecode'],
            request.form['fname'],
            request.form['lname'],
            request.form['designation'],
            request.form['pay_level'],
            request.form['gender'],
            request.form['dob'],
            request.form['doj'],
            request.form['mobile'],
            request.form['pan'],
            request.form['bank_account'],
            request.form['ifsc'],
            request.form['basic_salary'],
            request.form['transport_allowance'],
            request.form['hra'],
            request.form['nps']
        )

        cursor.execute("""
            INSERT INTO EMP VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, data)

        db.commit()
        flash("Employee added successfully!", "success")
        return redirect(url_for('home'))

    return render_template('index.html')

# ================= DISPLAY EMPLOYEES =================
@app.route('/display_employees')
@login_required
def display_employees():
    db, cursor = get_db()
    cursor.execute("SELECT * FROM EMP")
    employees = cursor.fetchall()
    return render_template('display_employees.html', employees=employees)

# ================= REMOVE EMPLOYEE =================
@app.route('/remove_employee', methods=['GET', 'POST'])
@login_required
def remove_employee():
    db, cursor = get_db()

    if request.method == 'POST':
        ecode = request.form['ecode']

        cursor.execute("SELECT * FROM EMP WHERE ECODE=%s", (ecode,))
        if cursor.fetchone():
            cursor.execute("DELETE FROM EMP WHERE ECODE=%s", (ecode,))
            db.commit()
            flash("Employee removed successfully!", "success")
        else:
            flash("Employee not found", "danger")

    return render_template('remove_employee.html')

# ================= PROMOTE EMPLOYEE =================
@app.route('/promote_employee', methods=['GET', 'POST'])
@login_required
def promote_employee():
    db, cursor = get_db()

    if request.method == 'POST':
        ecode = request.form['ecode']
        salary_increment = int(request.form['salary_increment'])
        new_designation = request.form['new_designation']

        cursor.execute("SELECT BASIC FROM EMP WHERE ECODE=%s", (ecode,))
        emp = cursor.fetchone()

        if emp:
            new_salary = emp[0] + salary_increment
            cursor.execute(
                "UPDATE EMP SET BASIC=%s, DESIG=%s WHERE ECODE=%s",
                (new_salary, new_designation, ecode)
            )
            db.commit()
            flash("Employee promoted successfully!", "success")
        else:
            flash("Employee not found", "danger")

    return render_template('promote_employee.html')

# ================= SEARCH EMPLOYEE =================
@app.route('/search_employee', methods=['GET', 'POST'])
@login_required
def search_employee():
    db, cursor = get_db()
    result = None

    if request.method == 'POST':
        search_type = request.form['search_type']
        search_value = request.form['search_value']

        if search_type == "ecode":
            cursor.execute("SELECT * FROM EMP WHERE ECODE=%s", (search_value,))
        elif search_type == "ename":
            cursor.execute("SELECT * FROM EMP WHERE FNAME LIKE %s", ('%' + search_value + '%',))
        else:
            flash("Invalid search type", "danger")
            return redirect(url_for('search_employee'))

        result = cursor.fetchall()
        if not result:
            flash("No employee found", "warning")

    return render_template('search_employee.html', result=result)

# ================= RUN =================
if __name__ == '__main__':
    app.run(debug=True)