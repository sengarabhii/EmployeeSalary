from flask import Flask

app= Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello, world'
@app.route('/test')
def test():
    return 'this is for testing '
@app.route('/home')
def home():
    return 'this is testing '
app.run(debug=True)