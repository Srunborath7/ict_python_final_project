from connection.connection import get_connection


class Product:
    """Product model representing the products table."""

    table = "products"

    def __init__(self, name=None, price=None, qty=None, category=None, id=None, created_at=None):
        self.id = id
        self.name = name
        self.price = price
        self.qty = qty
        self.category = category
        self.created_at = created_at

    def migrate(self):
        """Create the products table if it does not already exist."""
        with get_connection() as conn:
            conn.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {self.table} (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    qty INTEGER NOT NULL,
                    category TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()


if __name__ == "__main__":
    Product().migrate()
    print("Products table migrated successfully.")
