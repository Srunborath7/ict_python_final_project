import os
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QStackedWidget,
    QMessageBox,
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from view.category import Category
from view.product import Product


class Dashboard(QWidget):
    def __init__(self, username="User"):
        super().__init__()
        self.username = username
        self.setWindowTitle("Dashboard")
        self.setFixedSize(700, 520)
        self.create_ui()

    def create_ui(self):
     
        logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logo.jpg")
        logo_label = QLabel()
        logo_label.setPixmap(QPixmap(logo_path).scaled(36, 36, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        welcome_label = QLabel(f"Welcome, {self.username}")
        welcome_label.setObjectName("welcome_label")

        btn_product = QPushButton("Product")
        btn_category = QPushButton("Category")
        btn_logout = QPushButton("Logout")

        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(10)
        nav_layout.addWidget(logo_label)
        nav_layout.addWidget(welcome_label)
        nav_layout.addStretch()
        nav_layout.addWidget(btn_product)
        nav_layout.addWidget(btn_category)
        nav_layout.addWidget(btn_logout)

        # Stacked pages
        self.product_page = Product()
        self.category_page = Category()

        self.stack = QStackedWidget()
        self.stack.addWidget(self.product_page)   # index 0
        self.stack.addWidget(self.category_page)  # index 1

        btn_product.clicked.connect(self.open_product)
        btn_category.clicked.connect(self.open_category)
        btn_logout.clicked.connect(self.logout)

        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        layout.addLayout(nav_layout)
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def open_product(self):
        self.product_page.load_categories()
        self.product_page.load_products()
        self.stack.setCurrentIndex(0)

    def open_category(self):
        self.category_page.load_categories()
        self.stack.setCurrentIndex(1)

    def logout(self):
        reply = QMessageBox.question(
            self,
            "Confirm Logout",
            "Are you sure you want to logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            from view.login import Login

            self.login_window = Login()
            self.login_window.show()
            self.close()
