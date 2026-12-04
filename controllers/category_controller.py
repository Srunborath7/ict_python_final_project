from connection.connection import get_connection


class CategoryController:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM categories ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()
        return {"success": True, "message": "Categories loaded.", "data": rows}

    def create(self, name):
        if not name:
            return {"success": False, "message": "Please enter a category name!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM categories WHERE name = ?", (name,))
        if cursor.fetchone():
            conn.close()
            return {"success": False, "message": "Category already exists!", "data": None}

        cursor.execute("INSERT INTO categories (name) VALUES (?)", (name,))
        conn.commit()
        conn.close()
        return {"success": True, "message": "Category added successfully!", "data": {"name": name}}

    def update(self, category_id, name):
        if not category_id:
            return {"success": False, "message": "Please select a category!", "data": None}
        if not name:
            return {"success": False, "message": "Please enter a category name!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM categories WHERE name = ? AND id != ?",
            (name, category_id),
        )
        if cursor.fetchone():
            conn.close()
            return {"success": False, "message": "Category name already exists!", "data": None}

        cursor.execute("UPDATE categories SET name = ? WHERE id = ?", (name, category_id))
        conn.commit()
        conn.close()
        return {"success": True, "message": "Category updated successfully!", "data": {"id": category_id, "name": name}}

    def delete(self, category_id):
        if not category_id:
            return {"success": False, "message": "Please select a category!", "data": None}

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        conn.commit()
        conn.close()
        return {"success": True, "message": "Category deleted successfully!", "data": None}

    def get_summary(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM categories")
        total_categories = cursor.fetchone()[0]
        conn.close()
        return {
            "success": True,
            "message": "Category summary loaded.",
            "data": {"total_categories": total_categories},
        }
