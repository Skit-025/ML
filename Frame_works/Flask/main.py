from flask import Flask,render_template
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
    return render_template('index.html')

if __name__=='__main__':
    app.run(debug=True)  ## For auto restart  add here debug=True