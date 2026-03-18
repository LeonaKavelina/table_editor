from models.constants import DEFAULT_ROLE, ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER

class AuthController:
    def __init__(self):
        self.current_user = None
        # Тестовые пользователи
        self.users = [
            {"id": 1, "username": "admin", "password": "admin", 
             "role": ROLE_ADMIN, "full_name": "Администратор"},
            {"id": 2, "username": "editor", "password": "editor", 
             "role": ROLE_EDITOR, "full_name": "Редактор"},
            {"id": 3, "username": "viewer", "password": "viewer", 
             "role": ROLE_VIEWER, "full_name": "Наблюдатель"}
        ]
        self.next_id = 4
    
    def login(self, username, password):
        if not username or not password:
            return False, "Заполните все поля!"
        
        for user in self.users:
            if user["username"] == username and user["password"] == password:
                self.current_user = type('User', (), user)()
                return True, f"Добро пожаловать, {user['full_name']}!"
        
        return False, "Неверный логин или пароль!"
    
    def register(self, fullname, username, password):
        # Проверка уникальности
        for user in self.users:
            if user["username"] == username:
                return False, "Пользователь с таким именем уже существует!"
        
        # Новый пользователь получает роль Наблюдатель
        new_user = {
            "id": self.next_id,
            "username": username,
            "password": password,
            "role": DEFAULT_ROLE,
            "full_name": fullname
        }
        self.users.append(new_user)
        self.next_id += 1
        
        return True, "Регистрация прошла успешно!"
    
    def get_current_user(self):
        return self.current_user
    
    def get_all_users(self):
        """Получение списка всех пользователей"""
        return self.users.copy()
    
    def change_user_role(self, user_id, new_role):
        """Изменение роли пользователя"""
        for user in self.users:
            if user["id"] == user_id:
                # Проверка: нельзя снять последнего админа
                if user["role"] == ROLE_ADMIN and new_role != ROLE_ADMIN:
                    admin_count = sum(1 for u in self.users if u["role"] == ROLE_ADMIN)
                    if admin_count <= 1:
                        return False, "Нельзя снять роль администратора с последнего администратора!"
                
                user["role"] = new_role
                return True, f"Роль пользователя изменена на {new_role}"
        
        return False, "Пользователь не найден!"
    
    def delete_user(self, user_id):
        """Удаление пользователя"""
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                # Проверка: нельзя удалить последнего админа
                if user["role"] == ROLE_ADMIN:
                    admin_count = sum(1 for u in self.users if u["role"] == ROLE_ADMIN)
                    if admin_count <= 1:
                        return False, "Нельзя удалить последнего администратора!"
                
                del self.users[i]
                return True, "Пользователь удален!"
        
        return False, "Пользователь не найден!"