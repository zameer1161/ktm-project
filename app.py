from flask import Flask,render_template,request,redirect,session
from db import db_connection
from auth.login import auth_bp
from auth.user_registeration import register_bp

app = Flask(__name__)
app.secret_key = "ktm_rescue_super_secret_key"

app.register_blueprint(auth_bp)
app.register_blueprint(register_bp)


@app.route("/users/dashboard")

def users():
    return render_template('users_dashboard.html')

@app.route("/")

def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)