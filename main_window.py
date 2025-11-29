from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTabWidget
from PyQt5 import uic
from database import create_connection
from PyQt5.QtGui import QStandardItemModel, QStandardItem, QIcon

class MainWindow(QMainWindow):
    def __init__(self, user_data):
        super().__init__()
        uic.loadUi('main_window.ui', self)
        
        self.user = user_data
        self.setWindowTitle("WorldBoots")
        self.setWindowIcon(QIcon('Images/icon.png'))
        
        # Проверяем наличие обязательных объектов
        required_objects = ['lbl_welcome', 'tabWidget']
        for obj_name in required_objects:
            if not hasattr(self, obj_name):
                print(f"⚠️ ОБЪЕКТ {obj_name} НЕ НАЙДЕН! ПРОВЕРЬТЕ main_window.ui")
                QMessageBox.critical(self, "Ошибка", f"Объект {obj_name} отсутствует в интерфейсе!")
                self.close()
                return
        
        # Устанавливаем приветствие
        welcome_text = f"Добро пожаловать, {user_data['full_name']}!\nВаша роль: {user_data['role']}"
        self.lbl_welcome.setText(welcome_text)
        
        # Настройка вкладок
        self.setup_tabs()
        
        # Загрузка данных (если есть таблица)
        self.load_products_tab()

    def setup_tabs(self):
        """Скрываем вкладки в зависимости от роли"""
        role = self.user['role']
        
        # Администратор видит всё
        if role == "Администратор":
            return
        
        # Менеджер не видит управление пользователями
        if role == "Менеджер":
            # Удаляем вкладку "Пользователи"
            if hasattr(self, 'tab_users'):
                index = self.tabWidget.indexOf(self.tab_users)
                if index != -1:
                    self.tabWidget.removeTab(index)
            return
        
        # Клиент видит только каталог
        if role == "Авторизированный клиент":
            # Оставляем только первую вкладку
            while self.tabWidget.count() > 1:
                self.tabWidget.removeTab(1)
            return

    def load_products_tab(self):
        """Загружает товары в таблицу"""
        # Проверяем, существует ли таблица
        if not hasattr(self, 'tbl_products'):
            print("⚠️ Таблица tbl_products не найдена! Проверьте main_window.ui")
            return
        
        conn = create_connection()
        if not conn:
            return
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT article, name, price, stock_quantity, category 
                FROM Products 
                ORDER BY category, name
            """)
            products = cursor.fetchall()
            
            # Создаём модель
            model = QStandardItemModel()
            model.setHorizontalHeaderLabels([
                "Артикул", "Название", "Цена (₽)", "Остаток", "Категория"
            ])
            
            for product in products:
                row = [
                    QStandardItem(product['article']),
                    QStandardItem(product['name']),
                    QStandardItem(f"{product['price']:.2f}"),
                    QStandardItem(str(product['stock_quantity'])),
                    QStandardItem(product['category'])
                ]
                model.appendRow(row)
            
            # Устанавливаем модель
            self.tbl_products.setModel(model)
            self.tbl_products.resizeColumnsToContents()
            
        except Exception as e:
            print(f"❌ Ошибка загрузки товаров: {e}")
            QMessageBox.warning(self, "Ошибка", f"Не удалось загрузить товары:\n{str(e)}")
        finally:
            if conn and conn.is_connected():
                conn.close()