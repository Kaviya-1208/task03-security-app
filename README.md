\# Task 03 – OWASP Security Fixes



\## Project Overview

This project is a Flask web application demonstrating common web security improvements.



\## Technologies Used

\- Python

\- Flask

\- Flask-SQLAlchemy

\- Flask-WTF

\- Flask-Login

\- SQLite



\## Security Fixes Implemented

1\. SQL Injection Protection – Uses parameterized SQLAlchemy queries.

2\. Cross-Site Scripting (XSS) Protection – Escapes user input.

3\. Password Security – Uses password hashing.

4\. Authentication Protection – Protects dashboard routes with login requirements.

5\. CSRF Protection – Uses Flask-WTF CSRF protection.

6\. Security Headers – Adds browser security headers.



\## Testing

Automated tests were run using Python unittest.



Test results: 5 tests passed.



\## How to Run



1\. Install dependencies:



```bash

pip install -r requirements.txt

```



2\. Run the application:



```bash

python app.py

```



3\. Open:



`http://127.0.0.1:5000`



\## Author

Task 03 Security Project



