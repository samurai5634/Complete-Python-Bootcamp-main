import flask as F
from flask import render_template,request


s = F.Flask(__name__)

@s.route("/")
def Welcome():
    return "Welcome  our page"
@s.route("/dance")
def dance():
    return render_template("ind.html")
@s.route("/index",methods = ['GET'])
def d():
    return render_template("ind.html")
@s.route("/form",methods = ['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name} SIR"
    else: return render_template("form.html")


@s.route('/super/<int:score>')
def super(score):
    
    exp = {"score":score , "result" : 100}
    
    return render_template("fo.html",resu = exp,results = score)


if __name__ == "__main__":
    s.run(debug = True)
