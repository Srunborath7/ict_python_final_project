import os
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QHBoxLayout
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from controllers.auth_controller import AuthController

class Register(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Register Form")
        self.setFixedSize(400, 550)
        self.create_ui()

    def create_ui(self):

        logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logo.jpg")
        logo_label = QLabel()
        logo_label.setPixmap(QPixmap(logo_path).scaled(80, 80, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Title
        title = QLabel("Register")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Username
        label_username = QLabel("Username")
        self.edit_username = QLineEdit()
        self.edit_username.setPlaceholderText("Enter username")

        username_layout = QHBoxLayout()
        username_layout.addWidget(label_username)
        username_layout.addWidget(self.edit_username)

        # Email
        label_email = QLabel("Email")
        self.edit_email = QLineEdit()
        self.edit_email.setPlaceholderText("Enter email")

        email_layout = QHBoxLayout()
        email_layout.addWidget(label_email)
        email_layout.addWidget(self.edit_email)

        # Password
        label_password = QLabel("Password")
        self.edit_password = QLineEdit()
        self.edit_password.setPlaceholderText("Enter password")
        self.edit_password.setEchoMode(QLineEdit.EchoMode.Password)

        password_layout = QHBoxLayout()
        password_layout.addWidget(label_password)
        password_layout.addWidget(self.edit_password)

        # Confirm Password
        label_confirm_password = QLabel("Confirm Password")
        self.edit_confirm_password = QLineEdit()
        self.edit_confirm_password.setPlaceholderText("Confirm password")
        self.edit_confirm_password.setEchoMode(QLineEdit.EchoMode.Password)

        confirm_password_layout = QHBoxLayout()
        confirm_password_layout.addWidget(label_confirm_password)
        confirm_password_layout.addWidget(self.edit_confirm_password)

        # Register Button
        button_register = QPushButton("Register")
        button_register.clicked.connect(self.register)

        login_label = QLabel('Already have an account? <a href="#">Login</a>')
        login_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_label.linkActivated.connect(self.open_login)

        label_username.setFixedWidth(120)
        label_email.setFixedWidth(120)
        label_password.setFixedWidth(120)
        label_confirm_password.setFixedWidth(120)
        # Main Layout
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(30, 30, 30, 30)

        layout.addWidget(logo_label)
        layout.addWidget(title)
        layout.addLayout(username_layout)
        layout.addLayout(email_layout)
        layout.addLayout(password_layout)
        layout.addLayout(confirm_password_layout)
        layout.addWidget(button_register)
        layout.addWidget(login_label)
        self.setLayout(layout)

    def register(self):
        username = self.edit_username.text().strip()
        email = self.edit_email.text().strip()
        password = self.edit_password.text()
        confirm_password = self.edit_confirm_password.text()

        auth = AuthController()
        result = auth.register(username, email, password, confirm_password)

        if result["success"]:
            QMessageBox.information(self, "Success", result["message"])
            self.open_login()
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def open_login(self):
        from view.login import Login

        self.login_window = Login()
        self.login_window.show()
        self.close()
