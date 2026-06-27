# Building url dynamically
# Variable rule
# Jinja template engine

"""

    for writing expressions {{ }}
    for writing conditions loops and any python query {% %}
    for writing comments {# #}

"""
from flask  import Flask,render_template,request

# WSGI
app=Flask(__name__)

# Routes
@app.route('/')
def welcome():
    return 'Welcome to getpost methods'

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/submit',methods=['POST','GET'])
def submit():
    if request.method=='POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('useremail', '').strip()

        if not name.isalpha():
            return "Invalid name. Only letters allowed."
        if '@' not in email:
            return "Invalid email format."
        
        return f"Hello {name},\n your email is {email}"
    return render_template('form.html')
@app.route('/success/<int:score>')
def success(score):
    res=''
    if score>50:
        res+="PASSED"
    else:
        res+="FAILED"
    return render_template('result.html',result=res)

@app.route('/successer/<int:score>')
def successer(score):
    res=''
    if score>50:
        res+="PASSED"
    else:
        res+="FAILED"
    exp=[score,res]
    return render_template('result1.html',result=exp)

if __name__=='__main__':
    app.run(debug=True)