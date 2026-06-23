# Building url dynamically
from flask  import Flask,render_template,request,redirect,url_for

# WSGI
app=Flask(__name__)

# Routes
@app.route('/')
def welcome():
    return '<center><h1>Welcome to Dynamic urls</h1></center>'

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/results/<int:score>')
def results(score):
    status=''
    if score>50:
        status+="PASSED"
    else:
        status+="FAILED"
    res=[score,status]
    return render_template('result1.html',result=res)

@app.route('/submit',methods=['POST','GET'])
def submit():
    if request.method=='POST':
        name = request.form['name']
        roll = request.form['roll']
        cpp = float(request.form['cpp'])
        python = float(request.form['python'])
        es = float(request.form['es'])
        math = float(request.form['math'])
        total_marks=(cpp+python+es+math)//4
    else:
        return render_template('Exam_form.html')
    return redirect(url_for('results',score=total_marks))

if __name__=='__main__':
    app.run(debug=True)