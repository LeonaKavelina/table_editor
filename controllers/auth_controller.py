import json
import os
from datetime import datetime
from models.constants import DEFAULT_ROLE, ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER

class User:
    """Класс пользователя"""
    def __init__(self, user_dict):
        self.id = user_dict['id']
        self.username = user_dict['username']
        self.password = user_dict['password']
        self.role = user_dict['role']
        self.full_name = user_dict['full_name']
        self.created = user_dict.get('created', '')
    
    def to_dict(self):
        """Преобразование в словарь для сохранения"""
        return {
            'id': self.id,
            'username': self.username,
            'password': self.password,
            'role': self.role,
            'full_name': self.full_name,
            'created': self.created
        }

class AuthController:
    def __init__(self, users_file="users.json"):
        self.users_file = users_file
        self.current_user = None
        self.users = self.load_users()
        self.next_id = max([u.id for u in self.users] + [1]) + 1
    
    def load_users(self):
        """Загрузка пользователей из файла"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    users_data = json.load(f)
                    return [User(user_data) for user_data in users_data]
            except:
                return self.create_default_users()
        else:
            return self.create_default_users()
    
    def create_default_users(self):
        """Создание тестовых пользователей"""
        default_users_data = [
            {
                "id": 1,
                "username": "admin",
                "password": "admin",
                "role": ROLE_ADMIN,
                "full_name": "Администратор",
                "created": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            },
            {
                "id": 2,
                "username": "editor",
                "password": "editor",
                "role": ROLE_EDITOR,
                "full_name": "Редактор",
                "created": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            },
            {
                "id": 3,
                "username": "viewer",
                "password": "viewer",
                "role": ROLE_VIEWER,
                "full_name": "Наблюдатель",
                "created": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        ]
        users = [User(data) for data in default_users_data]
        self.save_users(users)
        return users
    
    def save_users(self, users=None):
        """Сохранение пользователей в файл"""
        if users is None:
            users = self.users
        try:
            users_data = [user.to_dict() for user in users]
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(users_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
            return False
    
    def login(self, username, password):
        """Вход в систему"""
        if not username or not password:
            return False, "Заполните все поля!"
        
        for user in self.users:
            if user.username == username and user.password == password:
                self.current_user = user
                return True, f"Добро пожаловать, {user.full_name}!"
        
        return False, "Неверный логин или пароль!"
    
    def register(self, fullname, username, password, role=None):
        """Регистрация нового пользователя с возможностью указать роль"""
        # Проверка уникальности
        for user in self.users:
            if user.username == username:
                return False, "Пользователь с таким именем уже существует!"
        
        # Если роль не указана, ставим DEFAULT_ROLE
        if role is None:
            role = DEFAULT_ROLE
        
        new_user_data = {
            "id": self.next_id,
            "username": username,
            "password": password,
            "role": role,
            "full_name": fullname,
            "created": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        new_user = User(new_user_data)
        self.users.append(new_user)
        self.next_id += 1
        
        # Сохраняем в файл
        if self.save_users():
            return True, "Регистрация прошла успешно!"
        else:
            return False, "Ошибка при сохранении пользователя"
    
    def get_current_user(self):
        """Получить текущего пользователя"""
        return self.current_user
    
    def get_all_users(self):
        """Получение списка всех пользователей"""
        return self.users.copy()
    
    def get_user_by_username(self, username):
        """Поиск пользователя по логину (НОВЫЙ МЕТОД)"""
        for user in self.users:
            if user.username == username:
                return user
        return None
    
    def change_user_role(self, user_id, new_role):
        """Изменение роли пользователя"""
        for user in self.users:
            if user.id == user_id:
                # Проверка: нельзя снять последнего админа
                if user.role == ROLE_ADMIN and new_role != ROLE_ADMIN:
                    admin_count = sum(1 for u in self.users if u.role == ROLE_ADMIN)
                    if admin_count <= 1:
                        return False, "Нельзя снять роль администратора с последнего администратора!"
                
                user.role = new_role
                self.save_users()
                return True, f"Роль пользователя изменена на {new_role}"
        
        return False, "Пользователь не найден!"
    
    def delete_user(self, user_id):
        """Удаление пользователя"""
        for i, user in enumerate(self.users):
            if user.id == user_id:
                # Проверка: нельзя удалить последнего админа
                if user.role == ROLE_ADMIN:
                    admin_count = sum(1 for u in self.users if u.role == ROLE_ADMIN)
                    if admin_count <= 1:
                        return False, "Нельзя удалить последнего администратора!"
                
                del self.users[i]
                self.save_users()
                return True, "Пользователь удален!"
        
        return False, "Пользователь не найден!"