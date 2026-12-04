from connection.connection import get_connection


class ProductController:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, qty, category FROM products ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()
        return {"success": True, "message": "Products loaded.", "data": rows}

    def create(self, name, price, qty, category):
        if not name or not price or not qty or not category:
            return {"success": False, "message": "Please fill all fields!", "data": None}

        try:
            price = float(price)
            qty = int(qty)
        except ValueError:
            return {"success": False, "message": "Price must be a number and Qty must be an integer!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, price, qty, category) VALUES (?, ?, ?, ?)",
            (name, price, qty, category),
        )
        conn.commit()
        conn.close()
        return {"success": True, "message": "Product added successfully!", "data": None}

    def update(self, product_id, name, price, qty, category):
        if not product_id:
            return {"success": False, "message": "Please select a product!", "data": None}

        if not name or not price or not qty or not category:
            return {"success": False, "message": "Please fill all fields!", "data": None}

        try:
            price = float(price)
            qty = int(qty)
        except ValueError:
            return {"success": False, "message": "Price must be a number and Qty must be an integer!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET name = ?, price = ?, qty = ?, category = ? WHERE id = ?",
            (name, price, qty, category, product_id),
        )
        conn.commit()
        conn.close()
        return {"success": True, "message": "Product updated successfully!", "data": None}

    def delete(self, product_id):
        if not product_id:
            return {"success": False, "message": "Please select a product!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()
        conn.close()
        return {"success": True, "message": "Product deleted successfully!", "data": None}

    def get_summary(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM products")
        total_products = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(qty) FROM products")
        total_qty = cursor.fetchone()[0] or 0

        cursor.execute("SELECT SUM(price * qty) FROM products")
        total_value = cursor.fetchone()[0] or 0

        conn.close()
        return {
            "success": True,
            "message": "Product summary loaded.",
            "data": {
                "total_products": total_products,
                "total_qty": total_qty,
                "total_value": total_value,
            },
        }
