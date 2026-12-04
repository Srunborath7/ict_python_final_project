import sys
from PyQt6.QtWidgets import QApplication

from assets.style import APP_STYLE
from models.category import Category
from models.product import Product
from models.user import User
from view.login import Login


def main():
    User().migrate()
    Category().migrate()
    Product().migrate()

    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLE)

    window = Login()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()