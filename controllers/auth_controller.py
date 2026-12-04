from connection.connection import get_connection


class AuthController:

    def login(self, email, password):
        # 1. Check empty fields
        if not email or not password:
            return {"success": False, "message": "Please fill all fields!", "data": None}
    
        # 2. Connect to database
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email, created_at FROM users WHERE email = ? AND password = ?",
            (email, password),
        )
        user = cursor.fetchone()
        conn.close()
    
        # 4. Check if user was found
        if user is None:
            return {"success": False, "message": "Invalid email or password!", "data": None}
    
        return {
            "success": True,
            "message": "Login Successfully!",
            "data": user,
        }
    
    def register(self, username, email, password, confirm_password):
        # 1. Check empty fields
        if not username or not email or not password or not confirm_password:
            return {"success": False, "message": "Please fill all fields!", "data": None}

        # 2. Check password match
        if password != confirm_password:
            return {"success": False, "message": "Password does not match!", "data": None}

        # 3. Connect to database
        conn = get_connection()
        cursor = conn.cursor()

        # 4. Check if username or email already exists
        cursor.execute(
            "SELECT * FROM users WHERE username = ? OR email = ?",
            (username, email),
        )
        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return {"success": False, "message": "Username or email already exists!", "data": None}

        # 5. Insert new user
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password),
        )
        conn.commit()
        conn.close()

        return {
            "success": True,
            "message": "Register Successfully!",
            "data": {"username": username, "email": email},
        }

    