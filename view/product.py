from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)
from PyQt6.QtCore import Qt

from controllers.category_controller import CategoryController
from controllers.product_controller import ProductController


class Product(QWidget):
    def __init__(self, on_change=None):
        super().__init__()
        self.controller = ProductController()
        self.category_controller = CategoryController()
        self.on_change = on_change
        self.selected_id = None
        self.setWindowTitle("Product Management")
        self.create_ui()
        self.load_categories()
        self.load_products()

    def create_ui(self):
        # Title
        title = QLabel("Product List")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Product Name
        label_name = QLabel("Name")
        label_name.setFixedWidth(80)
        self.edit_name = QLineEdit()
        self.edit_name.setPlaceholderText("Enter product name")
        name_layout = QHBoxLayout()
        name_layout.addWidget(label_name)
        name_layout.addWidget(self.edit_name)

        # Category Dropdown
        label_category = QLabel("Category")
        label_category.setFixedWidth(80)
        self.category_combo = QComboBox()
        self.category_combo.setPlaceholderText("Select category")
        category_layout = QHBoxLayout()
        category_layout.addWidget(label_category)
        category_layout.addWidget(self.category_combo)

        # Price
        label_price = QLabel("Price")
        label_price.setFixedWidth(80)
        self.edit_price = QLineEdit()
        self.edit_price.setPlaceholderText("Enter price")
        price_layout = QHBoxLayout()
        price_layout.addWidget(label_price)
        price_layout.addWidget(self.edit_price)

        # Quantity
        label_qty = QLabel("Qty")
        label_qty.setFixedWidth(80)
        self.edit_qty = QLineEdit()
        self.edit_qty.setPlaceholderText("Enter quantity")
        qty_layout = QHBoxLayout()
        qty_layout.addWidget(label_qty)
        qty_layout.addWidget(self.edit_qty)

        # Buttons
        button_add = QPushButton("Add")
        button_add.clicked.connect(self.add_product)

        button_update = QPushButton("Update")
        button_update.clicked.connect(self.update_product)

        button_delete = QPushButton("Delete")
        button_delete.clicked.connect(self.delete_product)

        button_clear = QPushButton("Clear")
        button_clear.clicked.connect(self.clear_form)

        button_layout = QHBoxLayout()
        button_layout.addWidget(button_add)
        button_layout.addWidget(button_update)
        button_layout.addWidget(button_delete)
        button_layout.addWidget(button_clear)

        # Table
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Price", "Qty", "Category"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.cellClicked.connect(self.select_row)

        # Main Layout
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)
        layout.addWidget(title)
        layout.addLayout(name_layout)
        layout.addLayout(category_layout)
        layout.addLayout(price_layout)
        layout.addLayout(qty_layout)
        layout.addLayout(button_layout)
        layout.addWidget(self.table)
        self.setLayout(layout)

    def load_categories(self):
        self.category_combo.clear()
        result = self.category_controller.get_all()
        for category in result["data"]:
            self.category_combo.addItem(category[1])
        self.category_combo.setCurrentIndex(-1)

    def load_products(self):
        result = self.controller.get_all()
        self.table.setRowCount(0)
        for row_idx, product in enumerate(result["data"]):
            prod_id, name, price, qty, category = product
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(prod_id)))
            self.table.setItem(row_idx, 1, QTableWidgetItem(name))
            self.table.setItem(row_idx, 2, QTableWidgetItem(str(price)))
            self.table.setItem(row_idx, 3, QTableWidgetItem(str(qty)))
            self.table.setItem(row_idx, 4, QTableWidgetItem(category))

    def select_row(self, row, _column):
        self.selected_id = int(self.table.item(row, 0).text())
        self.edit_name.setText(self.table.item(row, 1).text())
        self.edit_price.setText(self.table.item(row, 2).text())
        self.edit_qty.setText(self.table.item(row, 3).text())
        self.category_combo.setCurrentText(self.table.item(row, 4).text())

    def clear_form(self):
        self.selected_id = None
        self.edit_name.clear()
        self.edit_price.clear()
        self.edit_qty.clear()
        self.category_combo.setCurrentIndex(-1)
        self.table.clearSelection()

    def add_product(self):
        name = self.edit_name.text().strip()
        price = self.edit_price.text().strip()
        qty = self.edit_qty.text().strip()
        category = self.category_combo.currentText()

        result = self.controller.create(name, price, qty, category)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_products()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def update_product(self):
        name = self.edit_name.text().strip()
        price = self.edit_price.text().strip()
        qty = self.edit_qty.text().strip()
        category = self.category_combo.currentText()

        result = self.controller.update(self.selected_id, name, price, qty, category)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_products()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def delete_product(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Error", "Please select a product!")
            return

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this product?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete(self.selected_id)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_products()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])
