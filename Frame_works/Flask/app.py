from flask import Flask
# Define WSGI
# Use JINJA2

# WSGI
app=Flask(__name__)

# Welcome page
@app.route('/')
def welcome():
    return 'Welcome to my Flask app .'

@app.route('/index')
def index():
    return 'Hey your inside another page'

if __name__=='__main__':
    app.run(debug=True)  ## For auto restart  add here debug=True