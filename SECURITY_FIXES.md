
# Task 03 – OWASP Security Fixes

## Project Overview
A Python Flask application demonstrating web application security improvements.

## Technologies
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- Werkzeug
- SQLite

---

## 1. SQL Injection Protection

### Before (Illustrative vulnerable example)
```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
```

### After (Implemented)
```python
user = db.session.execute(
    db.select(User).where(User.username == username)
).scalar_one_or_none()
```

### Explanation
SQLAlchemy parameterizes database queries and prevents user input from being treated as SQL instructions.

### Test
`test_sql_injection_protection`

---

## 2. Cross-Site Scripting (XSS) Protection

### Before (Illustrative vulnerable example)
```python
return f"<h2>Hello, {name}!</h2>"
```

### After (Implemented)
```python
name = escape(request.args.get("name", ""))
return f"<h2>Hello, {name}!</h2>"
```

### Explanation
MarkupSafe escape() converts unsafe HTML characters into safe representations.

### Test
`test_xss_protection`

---

## 3. Password Security

### Before (Illustrative insecure example)
```python
user.password = password
```

### After (Implemented)
```python
password_hash = generate_password_hash(password)
```

Password verification:
```python
check_password_hash(user.password_hash, password)
```

### Explanation
Werkzeug securely hashes passwords instead of storing plain-text passwords.

---

## 4. Authentication and Access Control

### Before (Illustrative insecure example)
```python
@app.route("/dashboard")
def dashboard():
    return "Dashboard access granted"
```

### After (Implemented)
```python
@app.route("/dashboard")
@login_required
def dashboard():
    return (
        f"Welcome {escape(current_user.username)}! "
        "Dashboard access granted."
    )
```

### Explanation
Flask-Login's login_required decorator restricts dashboard access to authenticated users.

### Test
`test_dashboard_requires_login`

---

## 5. Cross-Site Request Forgery (CSRF) Protection

### Before (Illustrative insecure example)
```html
<form method="POST">
    <input name="username">
    <button type="submit">Login</button>
</form>
```

### After (Implemented)
```python
from flask_wtf.csrf import CSRFProtect, generate_csrf

csrf = CSRFProtect(app)
```

Forms include:
```html
<input type="hidden" name="csrf_token" value="TOKEN">
```

### Explanation
Flask-WTF validates CSRF tokens on form submissions.

### Test
`test_csrf_protection`

---

## 6. Security Response Headers

### Before (Illustrative example)
No additional security response headers configured.

### After (Implemented)
```python
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = (
        "strict-origin-when-cross-origin"
    )
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; "
        "frame-ancestors 'none'"
    )
    return response
```

### Explanation
These headers add browser-side protections against certain content injection and framing risks.

### Test
`test_security_headers`

---

## Automated Testing Results

Command:
```bash
python -m unittest test_security -v
```

Tests:
1. test_csrf_protection – PASS
2. test_dashboard_requires_login – PASS
3. test_home_page – PASS
4. test_security_headers – PASS
5. test_sql_injection_protection – PASS
6. test_xss_protection – PASS

Total: 6 tests passed.

---

## Security Configuration Note

The current application uses a development-only fallback SECRET_KEY and disables secure cookies for local HTTP testing.

Before production deployment:
- Set a strong SECRET_KEY through an environment variable.
- Enable SESSION_COOKIE_SECURE when using HTTPS.
- Never publish real secrets or database files.

## Repository

https://github.com/Kaviya-1208/task03-security-app
