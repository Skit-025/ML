# PUT and DELETE ---HTTP VERBS
# Working with APIS ---JSON

from flask import Flask,request,redirect,render_template,jsonify

#WSGI
app=Flask(__name__)

# Initial list

items=[
    {'ID':'Item1','Description':'This is item1'},
    {'ID':'Item2','Description':'This is item2'},
]
@app.route('/')
def homepage():
    return render_template('index1.html')

@app.route('/todo')
def main():
    pass
if __name__=='__main__':
    app.run(debug=True)