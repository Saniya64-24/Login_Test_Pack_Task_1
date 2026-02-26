BASE_URL = "http://127.0.0.1:5500/src/pages/Login_page.html"

INVALID_LOGIN_DATA = [

    # username, password, expected_field, expected_message

    ("", "", "both", None),
    ("admin", "", "password", "Password is required"),
    ("", "admin123", "username", "Username is required"),
    ("wrong", "admin123", "credential", "Invalid username!"),
    ("admin", "wrongpass", "credential", "Invalid password!"),
]

VALID_LOGIN_DATA = {
    "username": "admin ",
    "password": "admin123"
}