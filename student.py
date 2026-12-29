from flask import Flask,request,render_template
from uuid import UUID
app=Flask(__name__)

@app.route("/")
def home():
    return "Welcome to student portal"

@app.route("/Admin")
def admin():
    return "Admin Dashboard"

@app.route("/student/<string:name>/<uuid:marks>")
def student(name,marks):
    return f"{name} square {marks*marks} marks "

@app.route("/search")
def search():
    name=request.args.get("name","abc")
    course=request.args.get("course","uknown")
    return f"{name} and {course}"

@app.route("/html")
def html():
    f_name="yash"
    l_name="KAROLE"
    course="flask"
    age=18
    price=20
    qty=50
    a=20
    b=30
    colors=["red","yellow","pink"]
    return render_template("index.html",fn=f_name,ln=l_name,c=course,age=age,p=price,q=qty,a=a,b=b,colors=colors)

@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")
@app.route("/orders")
def orders():
    return render_template("orders.html")

if __name__=="__main__":
    app.run(debug=True)