
import bcrypt


def get_user(conn, username):
    """Return a user matching the username, or None."""
    return conn.execute(
        """
        SELECT id, username, password_hash, role
        FROM users
        WHERE username = ? COLLATE NOCASE
        """,
        (username.strip(),)
    ).fetchone()


def register_user(conn, username, password):
    """Register a user with a securely hashed password."""

    username = username.strip()

    if not username or "," in username:
        return False, "Username cannot be empty or contain a comma."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if get_user(conn, username) is not None:
        return False, "That username is already taken."

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    try:
        conn.execute(
            """
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash)
        )
        conn.commit()
        return True, "Registered successfully."

    except Exception:
        conn.rollback()
        return False, "Could not register user."


def login_user(conn, username, password):
    """Verify username and password."""

    user = get_user(conn, username)

    if user is None:
        return False, "Wrong username or password."

    password_hash = user[2]

    if bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8")
    ):
        return True, "Welcome back!"

    return False, "Wrong username or password."
