\# Security Fixes – Before and After



\## 1. SQL Injection Protection

\*\*Before:\*\* SQL query was vulnerable to unsafe user input.



\*\*After:\*\* SQLAlchemy parameterized queries are used to safely handle user input.



\## 2. Cross-Site Scripting (XSS)

\*\*Before:\*\* User input could be displayed without escaping.



\*\*After:\*\* MarkupSafe escape() is used to escape user input.



\## 3. Password Security

\*\*Before:\*\* Passwords should not be stored as plain text.



\*\*After:\*\* Werkzeug password hashing functions are used.



\## 4. Authentication Protection

\*\*Before:\*\* Dashboard access was not properly restricted.



\*\*After:\*\* Flask-Login @login\_required protects the dashboard.



\## 5. CSRF Protection

\*\*Before:\*\* Forms did not have CSRF protection.



\*\*After:\*\* Flask-WTF CSRFProtect validates form submissions.



\## 6. Security Headers

\*\*After:\*\* Security headers are added to HTTP responses, including X-Frame-Options and X-Content-Type-Options.



\## Test Evidence

Automated unittest results:



\- test\_dashboard\_requires\_login – PASS

\- test\_home\_page – PASS

\- test\_security\_headers – PASS

\- test\_sql\_injection\_protection – PASS

\- test\_xss\_protection – PASS



Total: 5 tests passed.



