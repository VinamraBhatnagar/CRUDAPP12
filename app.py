from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Employee(db.Model):
    __tablename__ = "employee"

    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False)

    def __init__(self, name, email):
        self.name = name
        self.email = email


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        employee = Employee(name=name, email=email)
        db.session.add(employee)
        db.session.commit()

        return redirect(url_for("home"))

    allemployee = Employee.query.all()
    return render_template("index.html", allemployee=allemployee)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.get_or_404(sno)
    db.session.delete(employee)
    db.session.commit()
    return redirect(url_for("home"))


@app.route("/update/<int:sno>", methods=["GET", "POST"])
def update(sno):
    employee = Employee.query.get_or_404(sno)

    if request.method == "POST":
        employee.name = request.form["name"]
        employee.email = request.form["email"]
        db.session.commit()
        return redirect(url_for("home"))

    return render_template("update.html", employee=employee)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
