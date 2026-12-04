
import unittest
from app import app, db, User
from werkzeug.security import generate_password_hash


class SecurityTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.client = app.test_client()

        with app.app_context():
            db.create_all()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_sql_injection_protection(self):
        response = self.client.get(
            "/search?username=' OR '1'='1"
        )
        self.assertEqual(response.status_code, 404)

    def test_xss_protection(self):
        response = self.client.get(
            "/greet?name=<script>alert(1)</script>"
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"<script>", response.data)

    def test_dashboard_requires_login(self):
        response = self.client.get(
            "/dashboard",
            follow_redirects=False
        )
        self.assertEqual(response.status_code, 302)

    def test_security_headers(self):
        response = self.client.get("/")
        self.assertEqual(
            response.headers["X-Content-Type-Options"],
            "nosniff"
        )
        self.assertEqual(
            response.headers["X-Frame-Options"],
            "DENY"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
