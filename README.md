# Python Final Project

A desktop **Product & Category Management** application built with **PyQt6** and **SQLite** using a simple MVC structure.

## Features

- **Authentication**
  - Login with email and password (`AuthController.login`)
  - Register new users with validation (`AuthController.register`)
  - Default user seeded on first run:
    - **Email:** `admin@gmail.com`
    - **Password:** `123456`
- **Dashboard**
  - Top navigation bar to switch between **Product** and **Category** pages, plus **Logout**
- **Category Management (CRUD)**
  - Add, update, delete, and list categories
- **Product Management (CRUD)**
  - Add, update, delete, and list products (`Name`, `Category`, `Price`, `Qty`)
  - Category dropdown populated from saved categories

## Project Structure

```text
python_final_project/
├── assets/
│   ├── __init__.py
│   └── style.py                # Shared PyQt6 stylesheet (APP_STYLE)
├── connection/
│   └── connection.py           # SQLite connection helper (get_connection)
├── controllers/
│   ├── auth_controller.py      # Login and registration logic/queries
│   ├── category_controller.py  # Category CRUD logic/queries
│   └── product_controller.py   # Product CRUD logic/queries
├── database/
│   └── app.db                  # SQLite database file (auto-created)
├── models/
│   ├── category.py             # Category table migration
│   ├── product.py              # Product table migration
│   └── user.py                 # User table migration + default user
├── view/
│   ├── category.py             # Category UI
│   ├── dashboard.py            # Dashboard window with QStackedWidget
│   ├── login.py                # Login UI
│   ├── product.py              # Product UI
│   └── register.py             # Register UI
└── main.py                     # Application entry point
```

## Requirements

- Python 3
- PyQt6

Install PyQt6 if needed:

```bash
pip install PyQt6
```

## How to Run

From the `python_final_project` directory, run:

```bash
python3 main.py
```

On startup, `main.py` automatically creates `database/app.db`, migrates the `users`, `categories`, and `products` tables, and opens the Login window.
