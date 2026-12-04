
from flask import Flask, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager, UserMixin, login_user,
    login_required, logout_user, current_user
)
from flask_wtf.csrf import CSRFProtect, generate_csrf
from werkzeug.security import generate_password_hash, check_password_hash
from markupsafe import escape
import os

app = Flask(__name__)

# Secure configuration
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "development-only-change-this-key"
)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///security.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # Local HTTP testing only

db = SQLAlchemy(app)
csrf = CSRFProtect(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


with app.app_context():
    db.create_all()


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# FIX 5: Security response headers
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; frame-ancestors 'none'"
    )
    return response


@app.route("/")
def home():
    return "Task 03 Security Project Running!"


# FIX 1: SQL Injection Protection
@app.route("/search")
def search_user():
    username = request.args.get("username", "")

    user = db.session.execute(
        db.select(User).where(User.username == username)
    ).scalar_one_or_none()

    if user:
        return jsonify({"message": "User found"})

    return jsonify({"message": "User not found"}), 404


# FIX 2: XSS Protection
@app.route("/greet")
def greet():
    name = escape(request.args.get("name", ""))
    return f"<h2>Hello, {name}!</h2>"


# User Registration with CSRF
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or len(password) < 8:
            return "Invalid registration details", 400

        existing = db.session.execute(
            db.select(User).where(User.username == username)
        ).scalar_one_or_none()

        if existing:
            return "Username already exists", 409

        user = User(
            username=username,
            password_hash=generate_password_hash(password)
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    token = generate_csrf()

    return """
    <h2>Register</h2>
    <form method="POST">
      <input type="hidden" name="csrf_token" value="{}">
      <input name="username" placeholder="Username" required>
      <input name="password" type="password"
             placeholder="Password (8+ characters)" required>
      <button type="submit">Register</button>
    </form>
    """.format(token)


# Secure Login with CSRF
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        user = db.session.execute(
            db.select(User).where(User.username == username)
        ).scalar_one_or_none()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for("dashboard"))

        return "Invalid username or password", 401

    token = generate_csrf()

    return """
    <h2>Login</h2>
    <form method="POST">
      <input type="hidden" name="csrf_token" value="{}">
      <input name="username" placeholder="Username" required>
      <input name="password" type="password" placeholder="Password" required>
      <button type="submit">Login</button>
    </form>
    """.format(token)


# FIX 3: Broken Access Control Protection
@app.route("/dashboard")
@login_required
def dashboard():
    return (
        f"Welcome {escape(current_user.username)}! "
        "Dashboard access granted."
    )


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=False)
