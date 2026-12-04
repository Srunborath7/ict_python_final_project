from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)
from PyQt6.QtCore import Qt

from controllers.category_controller import CategoryController


class Category(QWidget):
    def __init__(self, on_change=None):
        super().__init__()
        self.controller = CategoryController()
        self.on_change = on_change
        self.selected_id = None
        self.setWindowTitle("Category Management")
        self.create_ui()
        self.load_categories()

    def create_ui(self):
        # Title
        title = QLabel("Category List")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Category Name
        label_name = QLabel("Name")
        label_name.setFixedWidth(80)
        self.edit_name = QLineEdit()
        self.edit_name.setPlaceholderText("Enter category name")
        name_layout = QHBoxLayout()
        name_layout.addWidget(label_name)
        name_layout.addWidget(self.edit_name)

        # Buttons
        button_add = QPushButton("Add")
        button_add.clicked.connect(self.add_category)

        button_update = QPushButton("Update")
        button_update.clicked.connect(self.update_category)

        button_delete = QPushButton("Delete")
        button_delete.clicked.connect(self.delete_category)

        button_clear = QPushButton("Clear")
        button_clear.clicked.connect(self.clear_form)

        button_layout = QHBoxLayout()
        button_layout.addWidget(button_add)
        button_layout.addWidget(button_update)
        button_layout.addWidget(button_delete)
        button_layout.addWidget(button_clear)

        # Table
        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["ID", "Category Name"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.cellClicked.connect(self.select_row)

        # Main Layout
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)
        layout.addWidget(title)
        layout.addLayout(name_layout)
        layout.addLayout(button_layout)
        layout.addWidget(self.table)
        self.setLayout(layout)

    def load_categories(self):
        result = self.controller.get_all()
        self.table.setRowCount(0)
        for row_idx, category in enumerate(result["data"]):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(category[0])))
            self.table.setItem(row_idx, 1, QTableWidgetItem(category[1]))

    def select_row(self, row, _column):
        self.selected_id = int(self.table.item(row, 0).text())
        self.edit_name.setText(self.table.item(row, 1).text())

    def clear_form(self):
        self.selected_id = None
        self.edit_name.clear()
        self.table.clearSelection()

    def add_category(self):
        name = self.edit_name.text().strip()
        result = self.controller.create(name)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_categories()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def update_category(self):
        name = self.edit_name.text().strip()
        result = self.controller.update(self.selected_id, name)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_categories()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def delete_category(self):
        if not self.selected_id:
            QMessageBox.warning(self, "Error", "Please select a category!")
            return

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this category?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        result = self.controller.delete(self.selected_id)
        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.clear_form()
            self.load_categories()
            if self.on_change:
                self.on_change()
        else:
            QMessageBox.warning(self, "Error", result["message"])
