from connection.connection import get_connection


class Category:
    """Category model representing the categories table."""

    table = "categories"

    def __init__(self, name=None, id=None, created_at=None):
        self.id = id
        self.name = name
        self.created_at = created_at

    def migrate(self):
        """Create the categories table if it does not already exist."""
        with get_connection() as conn:
            conn.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {self.table} (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()


if __name__ == "__main__":
    Category().migrate()
    print("Categories table migrated successfully.")
