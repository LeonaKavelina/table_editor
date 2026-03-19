from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLineEdit, QLabel, QMessageBox, QFrame,
                             QStackedWidget, QWidget)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QPixmap, QPalette, QLinearGradient, QColor

class AuthDialog(QDialog):
    def __init__(self, auth_controller, parent=None):
        super().__init__(parent)
        self.auth_controller = auth_controller
        self.setWindowTitle("Авторизация")
        self.setModal(True)
        self.setWindowState(Qt.WindowMaximized)  # На весь экран
        
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                    stop:0 #f8e1e9, stop:1 #f0d1db);
            }
            QLineEdit {
                background-color: white;
                border: 2px solid #ffb6c1;
                border-radius: 25px;
                padding: 15px 20px;
                font-size: 16px;
                color: #8b3a4a;
                min-height: 50px;
                min-width: 400px;
            }
            QLineEdit:focus {
                border: 2px solid #ff69b4;
                background-color: #fff5f8;
            }
            QLineEdit::placeholder {
                color: #b05b6b;
                font-style: italic;
            }
            QPushButton {
                border: none;
                border-radius: 30px;
                padding: 15px 30px;
                font-size: 18px;
                font-weight: bold;
                min-width: 200px;
                min-height: 60px;
            }
            QPushButton#loginBtn {
                background-color: #ff8aa5;
                color: #8b3a4a;
            }
            QPushButton#loginBtn:hover {
                background-color: #ff7595;
            }
            QPushButton#registerBtn {
                background-color: #ffb6c1;
                color: #8b3a4a;
            }
            QPushButton#registerBtn:hover {
                background-color: #ffa0b5;
            }
            QPushButton#backBtn {
                background-color: #ffb6c1;
                color: #8b3a4a;
                font-size: 16px;
                min-width: 150px;
                min-height: 50px;
            }
            QPushButton#backBtn:hover {
                background-color: #ffa0b5;
            }
            QLabel {
                color: #8b3a4a;
            }
            QLabel#title {
                font-size: 48px;
                font-weight: bold;
                color: #8b3a4a;
            }
            QLabel#subtitle {
                font-size: 20px;
                color: #b05b6b;
            }
            QFrame {
                background-color: rgba(255, 255, 255, 0.3);
                border-radius: 20px;
            }
        """)
        
        # Центральный виджет для центрирования содержимого
        central_widget = QWidget(self)
        central_layout = QVBoxLayout(central_widget)
        central_layout.setAlignment(Qt.AlignCenter)
        
        # Стек для переключения между страницами
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setFixedSize(600, 700)
        
        # Страница входа
        self.login_page = self.create_login_page()
        self.stacked_widget.addWidget(self.login_page)
        
        # Страница регистрации
        self.register_page = self.create_register_page()
        self.stacked_widget.addWidget(self.register_page)
        
        central_layout.addWidget(self.stacked_widget)
        
        # Размещаем центральный виджет в диалоге
        main_layout = QVBoxLayout(self)
        main_layout.addWidget(central_widget)
        self.setLayout(main_layout)
        
        self.animate_window()
    
    def animate_window(self):
        self.animation = QPropertyAnimation(self, b"windowOpacity")
        self.animation.setDuration(800)
        self.animation.setStartValue(0)
        self.animation.setEndValue(1)
        self.animation.setEasingCurve(QEasingCurve.InOutQuad)
        self.animation.start()
    
    def create_login_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(30)
        layout.setAlignment(Qt.AlignCenter)
        
        # Заголовок
        title = QLabel("Добро пожаловать!")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel("Войдите в систему учёта студентов")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)
        
        layout.addSpacing(40)
        
        # Поля ввода
        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Логин")
        self.login_input.setMinimumWidth(400)
        layout.addWidget(self.login_input, 0, Qt.AlignCenter)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumWidth(400)
        layout.addWidget(self.password_input, 0, Qt.AlignCenter)
        
        layout.addSpacing(40)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(30)
        
        self.login_btn = QPushButton("Войти")
        self.login_btn.setObjectName("loginBtn")
        self.login_btn.clicked.connect(self.login)
        
        self.register_btn = QPushButton("Регистрация")
        self.register_btn.setObjectName("registerBtn")
        self.register_btn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        
        btn_layout.addWidget(self.login_btn)
        btn_layout.addWidget(self.register_btn)
        layout.addLayout(btn_layout)
        
        layout.addSpacing(30)
        
        # Подсказка
        hint_frame = QFrame()
        hint_frame.setMaximumWidth(400)
        hint_layout = QVBoxLayout(hint_frame)
        
        hint_title = QLabel("Тестовые пользователи:")
        hint_title.setStyleSheet("font-weight: bold; font-size: 14px; color: #8b3a4a;")
        hint_layout.addWidget(hint_title)
        
        hint_text = QLabel(
            "• Администратор: admin / admin\n"
            "• Редактор: editor / editor\n"
            "• Наблюдатель: viewer / viewer"
        )
        hint_text.setStyleSheet("color: #b05b6b; font-size: 13px;")
        hint_layout.addWidget(hint_text)
        
        layout.addWidget(hint_frame, 0, Qt.AlignCenter)
        
        return page
    
    def create_register_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignCenter)
        
        # Заголовок
        title = QLabel("Регистрация")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        layout.addSpacing(20)
        
        # Поля ввода
        self.reg_surname = QLineEdit()
        self.reg_surname.setPlaceholderText("Фамилия")
        self.reg_surname.setMinimumWidth(400)
        layout.addWidget(self.reg_surname, 0, Qt.AlignCenter)
        
        self.reg_name = QLineEdit()
        self.reg_name.setPlaceholderText("Имя")
        self.reg_name.setMinimumWidth(400)
        layout.addWidget(self.reg_name, 0, Qt.AlignCenter)
        
        self.reg_login = QLineEdit()
        self.reg_login.setPlaceholderText("Логин")
        self.reg_login.setMinimumWidth(400)
        layout.addWidget(self.reg_login, 0, Qt.AlignCenter)
        
        self.reg_password = QLineEdit()
        self.reg_password.setPlaceholderText("Пароль")
        self.reg_password.setEchoMode(QLineEdit.Password)
        self.reg_password.setMinimumWidth(400)
        layout.addWidget(self.reg_password, 0, Qt.AlignCenter)
        
        self.reg_confirm = QLineEdit()
        self.reg_confirm.setPlaceholderText("Подтверждение пароля")
        self.reg_confirm.setEchoMode(QLineEdit.Password)
        self.reg_confirm.setMinimumWidth(400)
        layout.addWidget(self.reg_confirm, 0, Qt.AlignCenter)
        
        layout.addSpacing(30)
        
        # Кнопки
        self.register_btn = QPushButton("Зарегистрироваться")
        self.register_btn.setObjectName("loginBtn")
        self.register_btn.setMinimumWidth(300)
        self.register_btn.clicked.connect(self.register)
        layout.addWidget(self.register_btn, 0, Qt.AlignCenter)
        
        self.back_btn = QPushButton("← Назад")
        self.back_btn.setObjectName("backBtn")
        self.back_btn.setMinimumWidth(200)
        self.back_btn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        layout.addWidget(self.back_btn, 0, Qt.AlignCenter)
        
        return page
    
    def login(self):
        username = self.login_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return
        
        success, msg = self.auth_controller.login(username, password)
        if success:
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", msg)
    
    def register(self):
        surname = self.reg_surname.text().strip()
        name = self.reg_name.text().strip()
        login = self.reg_login.text().strip()
        password = self.reg_password.text().strip()
        confirm = self.reg_confirm.text().strip()
        
        if not surname or not name or not login or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return
        
        if password != confirm:
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают!")
            return
        
        if len(password) < 3:
            QMessageBox.warning(self, "Ошибка", "Пароль должен быть не менее 3 символов!")
            return
        
        full_name = f"{surname} {name}"
        success, msg = self.auth_controller.register(full_name, login, password)
        
        if success:
            QMessageBox.information(self, "Успех", "Регистрация прошла успешно!")
            self.stacked_widget.setCurrentIndex(0)
            self.clear_register_fields()
        else:
            QMessageBox.warning(self, "Ошибка", msg)
    
    def clear_register_fields(self):
        self.reg_surname.clear()
        self.reg_name.clear()
        self.reg_login.clear()
        self.reg_password.clear()
        self.reg_confirm.clear()