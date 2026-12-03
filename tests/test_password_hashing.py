from werkzeug.security import generate_password_hash, check_password_hash
from mission_control import create_app
from mission_control.models import User

def test_password_hashing_audit():
    app = create_app("development")
    with app.app_context():
        user = User.query.filter_by(email="pilot@example.com").first()
        if user:
            assert user.password_hash.startswith("scrypt:")
            assert check_password_hash(user.password_hash, "strong-pass-123") is True
            assert check_password_hash(user.password_hash, "wrong-pass-999") is False

        # check hash isnt plaintext
        raw_pwd = "test-secret-password"
        hashed = generate_password_hash(raw_pwd)
        assert hashed.startswith("scrypt:")
        assert raw_pwd not in hashed
        assert check_password_hash(hashed, raw_pwd) is True
        assert check_password_hash(hashed, "wrong-secret") is False


if __name__ == "__main__":
    test_password_hashing_audit()
    print("Password hashing audit passed successfully.")
