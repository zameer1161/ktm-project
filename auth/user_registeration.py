from flask import Blueprint, request, render_template, redirect
from db import db_connection

# Create a Blueprint for registration
register_bp = Blueprint("register", __name__)

@register_bp.route("/register", methods=["GET", "POST"])
def register():
    error = None  # holds error message if something goes wrong

    # This block runs only when form is submitted
    if request.method == "POST":

        # 1. Read data sent from HTML form
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        # 2. Connect to database
        conn = db_connection()
        cursor = conn.cursor(dictionary=True)

        # 3. Check if email already exists
        cursor.execute(
            "SELECT id FROM users WHERE email=%s",
            (email,)
        )
        existing_user = cursor.fetchone()

        # 4. If email exists, show error
        if existing_user:
            error = "Email already registered"
            cursor.close()
            conn.close()

        # 5. If email does not exist, insert new user
        else:
            cursor.execute("""
                INSERT INTO users (name, email, password, role, is_active)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, email, password, "user", 1))

            conn.commit()   # VERY IMPORTANT: saves data
            cursor.close()
            conn.close()

            # After successful registration, go to login page
            return redirect("/login")

    # GET request OR error case
    return render_template("user_registeration.html", error=error)
