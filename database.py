import mysql.connector
from mysql.connector import Error

def create_connection():
    """Создаёт подключение к БД ShoeStore"""
    try:
        conn = mysql.connector.connect(
            host='MySQL-8.0',
            database='ShoeStore',
            user='root',          
            password=''           
        )
        if conn.is_connected():
            print("Подключение к БД успешно!")
            return conn
    except Error as e:
        print(f"Ошибка подключения к БД: {e}")
        return None

def verify_user(email, password):
    """Проверяет логин/пароль в таблице Users"""
    conn = create_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor(dictionary=True)
        # ВАЖНО: Используем %s для защиты от SQL-инъекций!
        cursor.execute(
            "SELECT user_id, role, full_name FROM Users WHERE email = %s AND password = %s",
            (email, password)
        )
        user = cursor.fetchone()
        return user  # Вернёт None, если пользователь не найден
    except Error as e:
        print(f"❌ Ошибка запроса: {e}")
        return None
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()