from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLineEdit, QLabel, QFormLayout, QMessageBox,
                             QStackedWidget, QWidget)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class AuthDialog(QDialog):
    def __init__(self, auth_controller, parent=None):
        super().__init__(parent)
        self.auth_controller = auth_controller
        self.setWindowTitle("Авторизация")
        self.setModal(True)
        self.setFixedSize(400, 350)
        
        # Устанавливаем розовый фон
        self.setStyleSheet("""
            QDialog {
                background-color: #fff0f5;
            }
            QLabel {
                color: #d45d79;
            }
            QLineEdit {
                padding: 8px;
                border: 2px solid #ffb6c1;
                border-radius: 8px;
                background-color: white;
                font-size: 12px;
            }
            QLineEdit:focus {
                border: 2px solid #ff69b4;
            }
            QPushButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                border: none;
                padding: 10px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #ffa0b5;
            }
            QPushButton:pressed {
                background-color: #ff8aa5;
            }
        """)
        
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Стек для переключения между страницами
        self.stacked_widget = QStackedWidget()
        
        # Страница входа
        self.login_page = self.create_login_page()
        
        # Страница регистрации
        self.register_page = self.create_register_page()
        
        self.stacked_widget.addWidget(self.login_page)
        self.stacked_widget.addWidget(self.register_page)
        
        layout.addWidget(self.stacked_widget)
        self.setLayout(layout)
    
    def create_login_page(self):
        """Создание страницы входа"""
        page = QWidget()
        page.setStyleSheet("background-color: #fff0f5;")
        layout = QVBoxLayout()
        layout.setSpacing(20)
        
        # Заголовок
        title = QLabel("Вход в систему")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #d45d79; margin: 10px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Форма входа
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        self.login_username = QLineEdit()
        self.login_username.setPlaceholderText("Введите имя пользователя")
        
        self.login_password = QLineEdit()
        self.login_password.setEchoMode(QLineEdit.Password)
        self.login_password.setPlaceholderText("Введите пароль")
        
        username_label = QLabel("Имя пользователя:")
        username_label.setStyleSheet("color: #d45d79; font-weight: bold;")
        
        password_label = QLabel("Пароль:")
        password_label.setStyleSheet("color: #d45d79; font-weight: bold;")
        
        form_layout.addRow(username_label, self.login_username)
        form_layout.addRow(password_label, self.login_password)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        button_layout = QVBoxLayout()
        button_layout.setSpacing(10)
        
        self.login_button = QPushButton("Войти")
        self.login_button.setMinimumHeight(40)
        self.login_button.clicked.connect(self.login)
        
        self.register_button = QPushButton("Зарегистрироваться")
        self.register_button.setMinimumHeight(40)
        self.register_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        
        button_layout.addWidget(self.login_button)
        button_layout.addWidget(self.register_button)
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        page.setLayout(layout)
        return page
    
    def create_register_page(self):
        """Создание страницы регистрации"""
        page = QWidget()
        page.setStyleSheet("background-color: #fff0f5;")
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Заголовок
        title = QLabel("Регистрация")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #d45d79; margin: 10px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Форма регистрации
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        form_layout.setLabelAlignment(Qt.AlignRight)
        
        self.reg_fullname = QLineEdit()
        self.reg_fullname.setPlaceholderText("Введите полное имя")
        
        self.reg_username = QLineEdit()
        self.reg_username.setPlaceholderText("Введите имя пользователя")
        
        self.reg_password = QLineEdit()
        self.reg_password.setEchoMode(QLineEdit.Password)
        self.reg_password.setPlaceholderText("Введите пароль")
        
        self.reg_confirm = QLineEdit()
        self.reg_confirm.setEchoMode(QLineEdit.Password)
        self.reg_confirm.setPlaceholderText("Подтвердите пароль")
        
        labels = ["Полное имя:", "Имя пользователя:", "Пароль:", "Подтверждение:"]
        fields = [self.reg_fullname, self.reg_username, self.reg_password, self.reg_confirm]
        
        for label_text, field in zip(labels, fields):
            label = QLabel(label_text)
            label.setStyleSheet("color: #d45d79; font-weight: bold;")
            form_layout.addRow(label, field)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        button_layout = QVBoxLayout()
        button_layout.setSpacing(10)
        
        self.save_button = QPushButton("Зарегистрироваться")
        self.save_button.setMinimumHeight(40)
        self.save_button.clicked.connect(self.register)
        
        self.back_button = QPushButton("Назад к входу")
        self.back_button.setMinimumHeight(40)
        self.back_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.back_button)
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        page.setLayout(layout)
        return page
    
    def login(self):
        username = self.login_username.text().strip()
        password = self.login_password.text().strip()
        
        success, message = self.auth_controller.login(username, password)
        
        if success:
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", message)
    
    def register(self):
        fullname = self.reg_fullname.text().strip()
        username = self.reg_username.text().strip()
        password = self.reg_password.text().strip()
        confirm = self.reg_confirm.text().strip()
        
        if not fullname or not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return
        
        if password != confirm:
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают!")
            return
        
        success, message = self.auth_controller.register(fullname, username, password)
        
        if success:
            QMessageBox.information(self, "Успех", "Регистрация прошла успешно!")
            self.stacked_widget.setCurrentIndex(0)
            # Очистка полей
            self.reg_fullname.clear()
            self.reg_username.clear()
            self.reg_password.clear()
            self.reg_confirm.clear()
        else:
            QMessageBox.warning(self, "Ошибка", message)