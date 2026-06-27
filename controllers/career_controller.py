from flask import Blueprint, render_template, request
from models.career_model import predict_career

career_blueprint = Blueprint("career", __name__)

@career_blueprint.route("/")
def home():
    return render_template("index.html")


@career_blueprint.route("/login")
def login():
    return render_template("login.html")


@career_blueprint.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@career_blueprint.route("/test")
def test():
    return render_template("test.html")


@career_blueprint.route("/predict", methods=["POST"])
def predict():

    q1 = request.form["q1"]
    q2 = request.form["q2"]
    q3 = request.form["q3"]

    career = predict_career(q1,q2,q3)

    return render_template("result.html",career=career)