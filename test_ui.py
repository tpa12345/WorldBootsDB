import sys
from PyQt5.QtWidgets import QApplication
from PyQt5 import uic

# Загружаем интерфейс
app = QApplication(sys.argv)
window = uic.loadUi('main_window.ui')

# Проверяем наличие объектов
print("Объекты в интерфейсе:")
print("- lbl_welcome:", hasattr(window, 'lbl_welcome'))
print("- tabWidget:", hasattr(window, 'tabWidget'))
print("- tbl_products:", hasattr(window, 'tbl_products'))

# Показываем окно
window.show()
sys.exit(app.exec_())