
# style.py

APP_STYLE = """
QWidget {
    background-color: #f4f6f9;
    font-family: Arial;
    font-size: 14px;
    color: #333333;
}

QLabel {
    color: #333333;
    font-size: 14px;
}

QLabel#title {
    font-size: 26px;
    font-weight: bold;
    color: #2563eb;
}

QLabel#welcome_label {
    font-size: 16px;
    font-weight: bold;
    color: #2563eb;
}

QFrame#summary_card {
    background-color: white;
    border: 1px solid #d1d5db;
    border-radius: 10px;
}

QLabel#card_title {
    background-color: transparent;
    color: #6b7280;
    font-size: 13px;
}

QLabel#card_value {
    background-color: transparent;
    color: #2563eb;
    font-size: 22px;
    font-weight: bold;
}
QLabel#welcome_label{
    font-size: 20px;
    font-weight: bold;
    color: #2563eb;
}
QLineEdit {
    background-color: white;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    padding: 10px;
    font-size: 14px;
}

QLineEdit:focus {
    border: 2px solid #2563eb;
}

QComboBox {
    background-color: white;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    padding: 10px;
    font-size: 14px;
}

QComboBox:focus {
    border: 2px solid #2563eb;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: white;
    border: 1px solid #d1d5db;
    selection-background-color: #2563eb;
    selection-color: white;
}

QPushButton {
    background-color: #2563eb;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 12px;
    font-size: 15px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #1d4ed8;
}

QPushButton:pressed {
    background-color: #1e40af;
}
"""
