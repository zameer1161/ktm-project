from flask import Flask,render_template,request,redirect,session,Blueprint
from db import db_connection

# app = Flask(__name__)
# app.secret_key = "ktm_rescue_super_secret_key"

auth_bp = Blueprint("auth",__name__)

@auth_bp.route("/login",methods=["GET", "POST"])
def login():
    error=None

    if request.method == "POST":
        email = request.form["email"]
        password = request.form['password']

        conn = db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""SELECT * FROM users WHERE email =%s AND password = %s AND is_active = 1""",
                       (email,password)
                       )
        
        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user:
            session['user_id'] = user["id"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect("/admin/dashboard")
            elif user["role"] == "mechanic":
                return redirect("/mechanic/dashboard")
            elif user["role"] == "user":
                return redirect("/users/dashboard")
            else:
                error = "Invalid email or password"

    return render_template('login.html',error=error)