import os
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QMessageBox,
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from controllers.auth_controller import AuthController


class Login(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Form")
        self.setFixedSize(400, 550)
        self.create_ui()

    def create_ui(self):

        logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logo.jpg")
        logo_label = QLabel()
        logo_label.setPixmap(QPixmap(logo_path).scaled(80, 80, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Login")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        email_label = QLabel("Email")
        email_label.setFixedWidth(80)
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Enter your email")
        email_layout = QHBoxLayout()
        email_layout.setSpacing(20)
        email_layout.addWidget(email_label)
        email_layout.addWidget(self.email_edit)

        password_label = QLabel("Password")
        password_label.setFixedWidth(80)
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Enter your password")
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        password_layout = QHBoxLayout()
        password_layout.setSpacing(20)
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_edit)

        button_login = QPushButton("Login")
        button_login.clicked.connect(self.login)
        register_label = QLabel('Don\'t have an account? <a href="#">Register</a>')
        register_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        register_label.linkActivated.connect(self.open_register)
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        layout.addStretch()
        layout.addWidget(logo_label)
        layout.addWidget(title)
        layout.addLayout(email_layout)
        layout.addLayout(password_layout)
        layout.addWidget(button_login)
        layout.addWidget(register_label)
        self.setLayout(layout)
        layout.addStretch()

    def login(self):
        email = self.email_edit.text().strip()
        password = self.password_edit.text()

        auth = AuthController()
        result = auth.login(email, password)

        if result["success"]:
            user = result["data"]
            QMessageBox.information(self, "Success", f"Welcome {user[1]}!")
            self.open_dashboard(user[1])
        else:
            QMessageBox.warning(self, "Error", result["message"])

    def open_dashboard(self, username):
        from view.dashboard import Dashboard

        self.dashboard_window = Dashboard(username)
        self.dashboard_window.show()
        self.close()

    def open_register(self):
        from view.register import Register

        self.register_window = Register()
        self.register_window.show()
        self.close()