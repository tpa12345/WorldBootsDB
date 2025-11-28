import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt5 import uic
from database import verify_user  # Импортируем функцию проверки

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('login_form.ui', self)
        self.btn_login.clicked.connect(self.login)

    def login(self):
        email = self.txt_Email.text()
        password = self.txt_Password.text()
        
        # Очищаем поле ошибки перед проверкой
        self.lbl_error.setText("")
        
        if not email or not password:
            self.lbl_error.setText("Заполните все поля!")
            return

        # Проверяем пользователя в БД
        user = verify_user(email, password)
        
        if user:
            QMessageBox.information(self, "Успешно", f"Добро пожаловать, {user['full_name']}!")
            self.open_main_window(user)
        else:
            self.lbl_error.setText("Неверный email или пароль")

    def open_main_window(self, user_data):
        """Открывает главное окно с данными пользователя"""
        self.main_window = MainWindow(user_data)
        self.main_window.show()
        self.close()

# Главное окно (заглушка для начала)
class MainWindow(QMainWindow):
    def __init__(self, user_data):
        super().__init__()
        self.setWindowTitle(f"Мир Обуви - {user_data['role']}")
        self.setGeometry(100, 100, 800, 600)
        # Позже здесь будет функционал для разных ролей

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec_())