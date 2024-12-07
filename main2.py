from flask import Flask, request, render_template
import mysql.connector as c

app = Flask(__name__)



cnx=c.connect(host="localhost",user="root",passwd="Sengar@123",database="mydatabase")

# Create cursor
cursor = cnx.cursor()
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        # Insert data into MySQL table
        query = "INSERT INTO users (name, email) VALUES (%s, %s)"
        cursor.execute(query, (name, email))
        cnx.commit()

        return 'Data submitted successfully!'
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)