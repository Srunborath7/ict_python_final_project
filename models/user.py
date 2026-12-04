from connection.connection import get_connection


class User:
    """User model representing the users table."""

    table = "users"

    def __init__(self, username=None, email=None, password=None, id=None, created_at=None):
        self.id = id
        self.username = username
        self.email = email
        self.password = password
        self.created_at = created_at

    def migrate(self):
        """Create the users table if it does not already exist."""
        with get_connection() as conn:
            conn.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {self.table} (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            # Insert a default user if it does not exist yet
            conn.execute(
                f"""
                INSERT OR IGNORE INTO {self.table} (username, email, password)
                VALUES (?, ?, ?)
                """,
                ("admin", "admin@gmail.com", "123456"),
            )
            conn.commit()


if __name__ == "__main__":
    User().migrate()
    print("Users table migrated successfully.")
