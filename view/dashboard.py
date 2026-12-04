import os
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QStackedWidget,
    QMessageBox,
    QFrame,
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from controllers.category_controller import CategoryController
from controllers.product_controller import ProductController
from view.category import Category
from view.product import Product
import view.login


class Dashboard(QWidget):
    def __init__(self, username="User"):
        super().__init__()
        self.username = username
        self.product_controller = ProductController()
        self.category_controller = CategoryController()
        self.setWindowTitle("Dashboard")
        self.setFixedSize(750, 620)
        self.create_ui()
        self.load_summary()

    def create_card(self, title_text):
        card = QFrame()
        card.setObjectName("summary_card")

        title = QLabel(title_text)
        title.setObjectName("card_title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        value = QLabel("0")
        value.setObjectName("card_value")
        value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.addWidget(title)
        card_layout.addWidget(value)
        card.setLayout(card_layout)
        return card, value

    def create_ui(self):
        # Top bar: icon + welcome + page switch buttons + logout
        logo_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "assets",
            "logo.jpg",
        )
        logo_label = QLabel()
        logo_label.setPixmap(
            QPixmap(logo_path).scaled(
                36,
                36,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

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

        # Summary report cards
        card_products, self.lbl_total_products = self.create_card("Total Products")
        card_categories, self.lbl_total_categories = self.create_card("Total Categories")
        card_qty, self.lbl_total_qty = self.create_card("Total Stock Qty")
        card_value, self.lbl_total_value = self.create_card("Total Stock Value")

        summary_layout = QHBoxLayout()
        summary_layout.setSpacing(10)
        summary_layout.addWidget(card_products)
        summary_layout.addWidget(card_categories)
        summary_layout.addWidget(card_qty)
        summary_layout.addWidget(card_value)

        # Stacked pages
        self.product_page = Product(on_change=self.load_summary)
        self.category_page = Category(on_change=self.load_summary)

        self.stack = QStackedWidget()
        self.stack.addWidget(self.product_page)   # index 0
        self.stack.addWidget(self.category_page)  # index 1

        btn_product.clicked.connect(self.open_product)
        btn_category.clicked.connect(self.open_category)
        btn_logout.clicked.connect(self.logout)

        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)
        layout.addLayout(nav_layout)
        layout.addLayout(summary_layout)
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def load_summary(self):
        product_data = self.product_controller.get_summary()["data"]
        category_data = self.category_controller.get_summary()["data"]

        self.lbl_total_products.setText(str(product_data["total_products"]))
        self.lbl_total_categories.setText(str(category_data["total_categories"]))
        self.lbl_total_qty.setText(str(product_data["total_qty"]))
        self.lbl_total_value.setText(f"${product_data['total_value']:.2f}")

    def open_product(self):
        self.product_page.load_categories()
        self.product_page.load_products()
        self.load_summary()
        self.stack.setCurrentIndex(0)

    def open_category(self):
        self.category_page.load_categories()
        self.load_summary()
        self.stack.setCurrentIndex(1)

    def logout(self):
        reply = QMessageBox.question(
            self,
            "Confirm Logout",
            "Are you sure you want to logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.login_window = view.login.Login()
            self.login_window.show()
            self.close()
