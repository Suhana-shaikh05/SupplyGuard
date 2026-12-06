
import re
from functools import wraps

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    current_app
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.database import (
    create_user,
    get_user_by_email,
    get_user_by_id
)


auth = Blueprint("auth", __name__)


# ==========================================
# LOGIN REQUIRED DECORATOR
# ==========================================

def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        user_id = session.get("user_id")

        if not user_id:
            flash(
                "Please log in to access SupplyGuard.",
                "error"
            )
            return redirect(url_for("auth.login"))

        user = get_user_by_id(current_app, user_id)

        if user is None:
            session.clear()
            flash(
                "Your session is invalid. Please log in again.",
                "error"
            )
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped_view


# ==========================================
# USER REGISTRATION
# ==========================================

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")
        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not username or not email or not password:
            flash("Please fill in all required fields.", "error")
            return render_template("register.html")

        if len(username) < 3 or len(username) > 30:
            flash(
                "Username must contain 3 to 30 characters.",
                "error"
            )
            return render_template("register.html")

        if not re.fullmatch(r"[A-Za-z0-9_]+", username):
            flash(
                "Username can contain letters, numbers and underscores only.",
                "error"
            )
            return render_template("register.html")

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Please enter a valid email address.", "error")
            return render_template("register.html")

        if len(password) < 8:
            flash(
                "Password must contain at least 8 characters.",
                "error"
            )
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        password_hash = generate_password_hash(password)

        created = create_user(
            current_app,
            username,
            email,
            password_hash
        )

        if not created:
            flash(
                "Username or email is already registered.",
                "error"
            )
            return render_template("register.html")

        flash(
            "Registration successful. Please log in.",
            "success"
        )

        return redirect(url_for("auth.login"))

    return render_template("register.html")


# ==========================================
# USER LOGIN
# ==========================================

@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")

        if not email or not password:
            flash(
                "Please enter your email and password.",
                "error"
            )
            return render_template("login.html")

        user = get_user_by_email(current_app, email)

        if user is None or not check_password_hash(
            user["password_hash"],
            password
        ):
            flash("Invalid email or password.", "error")
            return render_template("login.html")

        session.clear()

        session["user_id"] = user["id"]
        session["username"] = user["username"]

        flash(
            "Login successful. Welcome to SupplyGuard!",
            "success"
        )

        return redirect(url_for("main.home"))

    return render_template("login.html")


# ==========================================
# USER LOGOUT
# ==========================================

@auth.route("/logout", methods=["POST"])
def logout():

    session.clear()

    flash(
        "You have been logged out successfully.",
        "success"
    )

    return redirect(url_for("auth.login"))
