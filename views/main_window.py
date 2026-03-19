from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QMessageBox, QFileDialog, QLineEdit, QLabel, 
                             QGroupBox, QHeaderView, QFrame, QComboBox,
                             QApplication, QTabWidget, QDialog, QScrollArea,
                             QToolButton, QInputDialog)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from models.constants import ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER, GROUPS
from database import Database
import random
import string

class MainWindow(QMainWindow):
    def __init__(self, user, auth_controller=None, db=None):
        super().__init__()
        self.user = user
        self.auth_controller = auth_controller
        self.db = db if db else Database()
        self.current_group = "Все группы"

        self.cat_counter = 0      
        self.cat_label = None
        self.fact_bubble = None

        
        self.setWindowTitle(f"Редактор таблиц - {user.full_name}")
        self.setWindowState(Qt.WindowMaximized)
        self.setFont(QFont("Segoe UI", 10))
        
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                    stop:0 #f8e1e9, stop:1 #f0d1db);
            }
            
            QTabWidget::pane {
                border: none;
                border-radius: 15px;
                background-color: rgba(255, 255, 255, 0.9);
            }
            
            QTabBar::tab {
                background-color: transparent;
                color: #b05b6b;
                padding: 18px 40px;
                margin-right: 8px;
                border-top-left-radius: 20px;
                border-top-right-radius: 20px;
                font-weight: bold;
                font-size: 16px;
                min-width: 200px;
            }
            QTabBar::tab:selected {
                background-color: rgba(255, 255, 255, 0.95);
                color: #8b3a4a;
                border-bottom: 4px solid #ff8aa5;
            }
            QTabBar::tab:hover:!selected {
                background-color: rgba(255, 255, 255, 0.5);
            }
            
            QGroupBox {
                font-weight: bold;
                border: none;
                border-radius: 15px;
                margin-top: 15px;
                padding-top: 15px;
                background-color: rgba(255, 255, 255, 0.8);
                color: #8b3a4a;
                font-size: 13px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 10px 0 10px;
                color: #8b3a4a;
                font-size: 15px;
            }
            
            QPushButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                border: none;
                padding: 10px 18px;
                border-radius: 25px;
                font-weight: bold;
                font-size: 13px;
                min-width: 100px;
                min-height: 35px;
            }
            QPushButton:hover {
                background-color: #ffa0b5;
            }
            QPushButton:pressed {
                background-color: #ff8aa5;
            }
            
            QToolButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                border: none;
                padding: 8px 12px;
                border-radius: 20px;
                font-weight: bold;
                font-size: 16px;
                min-width: 40px;
                min-height: 40px;
            }
            QToolButton:hover {
                background-color: #ffa0b5;
            }
            
            QLineEdit {
                padding: 10px 15px;
                border: 2px solid #ffb6c1;
                border-radius: 25px;
                background-color: white;
                font-size: 13px;
                min-height: 35px;
            }
            QLineEdit:focus {
                border: 2px solid #ff69b4;
            }
            
            QTableWidget {
                background-color: white;
                gridline-color: #ffe4e9;
                border-radius: 15px;
                selection-background-color: #ffb6c1;
                selection-color: #8b3a4a;
                font-size: 12px;
            }
            QHeaderView::section {
                background-color: #ffb6c1;
                color: #8b3a4a;
                padding: 12px;
                border: none;
                font-weight: bold;
                font-size: 13px;
            }
            
            QStatusBar {
                background-color: #ffe4e9;
                color: #8b3a4a;
                border-radius: 8px;
                padding: 5px;
            }
            
            QLabel {
                color: #8b3a4a;
                font-size: 13px;
            }
            
            QFrame {
                background-color: rgba(255, 255, 255, 0.7);
                border-radius: 10px;
                padding: 5px;
            }
            
            QComboBox {
                background-color: #ffe4e9;
                border: 2px solid #ffb6c1;
                border-radius: 20px;
                padding: 8px 15px 8px 15px;
                min-width: 150px;
                min-height: 35px;
                font-size: 13px;
                color: #8b3a4a;
                selection-background-color: #ffb6c1;
            }

            QComboBox:hover {
                border: 2px solid #ff8aa5;
                background-color: #fff0f5;
            }

            QComboBox::drop-down {
                border: none;
                width: 30px;
                border-top-right-radius: 20px;
                border-bottom-right-radius: 20px;
            }

            QComboBox::down-arrow {
                image: none;
                border-left: 6px solid transparent;
                border-right: 6px solid transparent;
                border-top: 8px solid #8b3a4a;
                width: 0;
                height: 0;
                margin-right: 5px;
            }

            QComboBox QAbstractItemView {
                background-color: white;
                border: 2px solid #ffb6c1;
                border-radius: 15px;
                padding: 5px;
                outline: none;
            }

            QComboBox QAbstractItemView::item {
                padding: 8px 15px;
                border-radius: 10px;
                color: #8b3a4a;
            }

            QComboBox QAbstractItemView::item:hover {
                background-color: #ffb6c1;
                color: #8b3a4a;
            }

            QComboBox QAbstractItemView::item:selected {
                background-color: #ff8aa5;
                color: white;
            }
        """) 
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        top_panel = self.create_top_panel()
        main_layout.addLayout(top_panel)
        
        self.tab_widget = QTabWidget()
        
        self.table_tab = QWidget()
        self.setup_table_tab()
        self.tab_widget.addTab(self.table_tab, "СТУДЕНТЫ")
        
        if self.user.role == ROLE_ADMIN:
            self.users_tab = QWidget()
            self.setup_users_tab()
            self.tab_widget.addTab(self.users_tab, "УПРАВЛЕНИЕ ПОЛЬЗОВАТЕЛЯМИ")
        
        main_layout.addWidget(self.tab_widget)
        
        self.apply_role_restrictions()
        self.load_students()
    
    def create_top_panel(self):
        layout = QHBoxLayout()
        
        info_frame = QFrame()
        info_layout = QHBoxLayout(info_frame)
        info_layout.setContentsMargins(10, 5, 10, 5)
        
        user_info = QLabel(f"{self.user.full_name}")
        user_info.setStyleSheet("color: #8b3a4a; font-weight: bold; font-size: 14px;")
        
        info_layout.addWidget(user_info)
        info_layout.addStretch()
        
        self.logout_button = QPushButton("Выйти")
        self.logout_button.setMinimumWidth(100)
        self.logout_button.setStyleSheet("""
            QPushButton {
                background-color: #ff8aa5;
                color: #8b3a4a;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #ff7595;
            }
        """)
        self.logout_button.clicked.connect(self.logout)
        
        layout.addWidget(info_frame)
        layout.addStretch()
        layout.addWidget(self.logout_button)
        
        return layout
    
    def setup_table_tab(self):
        layout = QVBoxLayout(self.table_tab)
        layout.setSpacing(15)
        
        groups_panel = self.create_groups_panel()
        layout.addWidget(groups_panel)
        
        self.input_group = self.create_input_panel()
        if self.user.role != ROLE_VIEWER:
            layout.addWidget(self.input_group)
        
        self.create_table_with_scroll()
        layout.addWidget(self.table_scroll)
        
        control_group = self.create_control_panel()
        layout.addWidget(control_group)
    
    def create_groups_panel(self):
        group = QGroupBox("Фильтр по группам")
        layout = QHBoxLayout()
        layout.setSpacing(10)
        
        self.prev_group_btn = QPushButton("<")
        self.prev_group_btn.setMaximumWidth(40)
        self.prev_group_btn.clicked.connect(self.prev_group)
        
        self.groups_combo = QComboBox()
        self.groups_combo.addItem("Все группы")
        for group_name in GROUPS:
            self.groups_combo.addItem(group_name)
        self.groups_combo.currentTextChanged.connect(self.on_group_changed)
        
        self.next_group_btn = QPushButton(">")
        self.next_group_btn.setMaximumWidth(40)
        self.next_group_btn.clicked.connect(self.next_group)
        
        self.add_group_btn = QPushButton("+")
        self.add_group_btn.setMaximumWidth(40)
        self.add_group_btn.setToolTip("Добавить новую группу")
        self.add_group_btn.clicked.connect(self.add_new_group)
        
        if self.user.role != ROLE_ADMIN:
            self.add_group_btn.setVisible(False)
        
        layout.addWidget(QLabel("Группа:"))
        layout.addWidget(self.prev_group_btn)
        layout.addWidget(self.groups_combo)
        layout.addWidget(self.next_group_btn)
        layout.addStretch()
        layout.addWidget(self.add_group_btn)
        
        group.setLayout(layout)
        return group
    
    def create_table_with_scroll(self):
        self.table_scroll = QScrollArea()
        self.table_scroll.setWidgetResizable(True)
        self.table_scroll.setMinimumHeight(400)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "ФИО", "Возраст", "Группа"])
        self.table.hideColumn(0)
        
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setShowGrid(True)
        self.table.verticalHeader().setDefaultSectionSize(45)
        
        self.table.cellDoubleClicked.connect(self.open_student_profile)
        
        scroll_layout.addWidget(self.table)
        self.table_scroll.setWidget(scroll_content)
    
    def load_students(self):
        """Загрузка студентов из БД"""
        if self.current_group == "Все группы":
            students = self.db.get_all_students()
        else:
            students = self.db.get_students_by_group(self.current_group)
        
        self.table.setRowCount(len(students))
        for row, student in enumerate(students):
            student_id, last_name, first_name, middle_name, age, group_name = student
            full_name = f"{last_name} {first_name} {middle_name}".strip()
            
            self.table.setItem(row, 0, QTableWidgetItem(str(student_id)))
            self.table.setItem(row, 1, QTableWidgetItem(full_name))
            self.table.setItem(row, 2, QTableWidgetItem(str(age)))
            self.table.setItem(row, 3, QTableWidgetItem(group_name))
        
        self.statusBar().showMessage(f"Всего записей: {self.table.rowCount()} | Группа: {self.current_group}")
    
    def on_group_changed(self, group_name):
        self.current_group = group_name
        self.load_students()
    
    def prev_group(self):
        current_index = self.groups_combo.currentIndex()
        if current_index > 0:
            self.groups_combo.setCurrentIndex(current_index - 1)
    
    def next_group(self):
        current_index = self.groups_combo.currentIndex()
        if current_index < self.groups_combo.count() - 1:
            self.groups_combo.setCurrentIndex(current_index + 1)
    
    def add_new_group(self):
        new_group, ok = QInputDialog.getText(self, "Новая группа", "Введите название группы:")
        if ok and new_group:
            if new_group not in GROUPS:
                GROUPS.append(new_group)
                self.groups_combo.addItem(new_group)
                QMessageBox.information(self, "Успех", f"Группа {new_group} добавлена!")
            else:
                QMessageBox.warning(self, "Ошибка", "Такая группа уже существует!")
    
    def setup_users_tab(self):
        """Настройка вкладки управления пользователями"""
        layout = QVBoxLayout(self.users_tab)
        layout.setSpacing(15)
        
        title = QLabel("Пользователи системы")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #d45d79; margin: 10px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        self.users_table = QTableWidget()
        self.users_table.setColumnCount(5)
        self.users_table.setHorizontalHeaderLabels(["ID", "Полное имя", "Логин", "Роль", ""])
        
        header = self.users_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        
        self.users_table.verticalHeader().setDefaultSectionSize(60)
        self.users_table.setAlternatingRowColors(True)
        self.users_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        self.refresh_users_table()
        layout.addWidget(self.users_table)
        
        users_btn_layout = QHBoxLayout()
        
        self.refresh_users_btn = QPushButton("Обновить список")
        self.refresh_users_btn.setMinimumWidth(120)
        self.refresh_users_btn.clicked.connect(self.refresh_users_table)
        
        users_btn_layout.addWidget(self.refresh_users_btn)
        users_btn_layout.addStretch()
        
        layout.addLayout(users_btn_layout)
        
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: #ffb6c1; max-height: 2px;")
        layout.addWidget(line)
        
        title2 = QLabel("Пароли студентов")
        title2.setFont(QFont("Arial", 16, QFont.Bold))
        title2.setStyleSheet("color: #d45d79; margin: 20px 10px 10px 10px;")
        title2.setAlignment(Qt.AlignCenter)
        layout.addWidget(title2)
        
        self.student_passwords_table = QTableWidget()
        self.student_passwords_table.setColumnCount(4)
        self.student_passwords_table.setHorizontalHeaderLabels(["ID студента", "ФИО студента", "Логин", "Пароль"])
        
        header = self.student_passwords_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        
        self.student_passwords_table.verticalHeader().setDefaultSectionSize(60)
        self.student_passwords_table.setAlternatingRowColors(True)
        
        self.refresh_student_passwords()
        layout.addWidget(self.student_passwords_table)
        
        passwords_btn_layout = QHBoxLayout()
        
        self.refresh_passwords_btn = QPushButton("Обновить пароли")
        self.refresh_passwords_btn.setMinimumWidth(150)
        self.refresh_passwords_btn.clicked.connect(self.refresh_student_passwords)
        
        self.generate_passwords_btn = QPushButton("Сгенерировать пароли")
        self.generate_passwords_btn.setMinimumWidth(150)
        self.generate_passwords_btn.setStyleSheet("background-color: #ffa0b5;")
        self.generate_passwords_btn.clicked.connect(self.generate_student_passwords)
        
        passwords_btn_layout.addWidget(self.refresh_passwords_btn)
        passwords_btn_layout.addWidget(self.generate_passwords_btn)
        passwords_btn_layout.addStretch()
        
        layout.addLayout(passwords_btn_layout)
    
    def refresh_users_table(self):
        if not self.auth_controller:
            return
        
        users = self.auth_controller.get_all_users()
        self.users_table.setRowCount(len(users))
        
        for row, user in enumerate(users):
            id_item = QTableWidgetItem(str(user.id))
            id_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 0, id_item)
            
            name_item = QTableWidgetItem(user.full_name)
            name_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 1, name_item)
            
            login_item = QTableWidgetItem(user.username)
            login_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 2, login_item)
            
            role_combo = QComboBox()
            role_combo.addItems([ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER])
            role_combo.setCurrentText(user.role)
            
            if user.username == self.user.username:
                role_combo.setEnabled(False)
            elif user.role == ROLE_ADMIN and self.count_admins() <= 1:
                role_combo.setEnabled(False)
            else:
                role_combo.currentTextChanged.connect(
                    lambda text, u=user: self.change_user_role(u, text)
                )
            
            self.users_table.setCellWidget(row, 3, role_combo)
            self.users_table.setItem(row, 4, QTableWidgetItem(""))
    
    def count_admins(self):
        if not self.auth_controller:
            return 0
        count = 0
        for user in self.auth_controller.get_all_users():
            if user.role == ROLE_ADMIN:
                count += 1
        return count
    
    def change_user_role(self, user, new_role):
        if user.username == self.user.username:
            QMessageBox.warning(self, "Ошибка", "Нельзя изменить свою роль!")
            self.refresh_users_table()
            return
        
        if user.role == ROLE_ADMIN and new_role != ROLE_ADMIN and self.count_admins() <= 1:
            QMessageBox.warning(self, "Ошибка", "Нельзя изменить роль последнего администратора!")
            self.refresh_users_table()
            return
        
        success, message = self.auth_controller.change_user_role(user.id, new_role)
        if success:
            self.refresh_users_table()
        else:
            QMessageBox.warning(self, "Ошибка", message)
            self.refresh_users_table()
    
    def generate_random_password(self, length=8):
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))
    
    def generate_student_passwords(self):
        students = self.db.get_all_students()
        generated_count = 0
        
        for student in students:
            student_id, last_name, first_name, middle_name, age, group_name = student
            full_name = f"{last_name} {first_name} {middle_name}".strip()
            
            login_base = f"{last_name.lower()}_{first_name[0].lower()}" if first_name else last_name.lower()
            
            login = login_base
            counter = 1
            while self.auth_controller.get_user_by_username(login):
                login = f"{login_base}{counter}"
                counter += 1
            
            password = self.generate_random_password()
            
            success, _ = self.auth_controller.register(full_name, login, password, role=ROLE_VIEWER)
            if success:
                generated_count += 1
        
        self.refresh_student_passwords()
        QMessageBox.information(self, "Успех", f"Сгенерировано паролей: {generated_count}")
    
    def refresh_student_passwords(self):
        if not self.auth_controller:
            return
        
        viewers = [u for u in self.auth_controller.get_all_users() if u.role == ROLE_VIEWER]
        
        self.student_passwords_table.setRowCount(len(viewers))
        
        for row, user in enumerate(viewers):
            student_info = self.find_student_by_name(user.full_name)
            
            self.student_passwords_table.setItem(row, 0, 
                QTableWidgetItem(str(student_info[0]) if student_info else "—"))
            self.student_passwords_table.setItem(row, 1, QTableWidgetItem(user.full_name))
            self.student_passwords_table.setItem(row, 2, QTableWidgetItem(user.username))
            self.student_passwords_table.setItem(row, 3, QTableWidgetItem(user.password))
    
    def find_student_by_name(self, full_name):
        students = self.db.get_all_students()
        
        for student in students:
            student_id, last_name, first_name, middle_name, age, group_name = student
            student_full = f"{last_name} {first_name} {middle_name}".strip()
            if student_full == full_name:
                return student
        return None
    
    def create_input_panel(self):
        group = QGroupBox("Добавление нового студента")
        
        layout = QHBoxLayout()
        layout.setSpacing(15)
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("ФИО")
        self.name_input.setMinimumWidth(250)
        
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Возраст")
        self.age_input.setMinimumWidth(100)
        
        self.group_input = QComboBox()
        self.group_input.addItems(GROUPS)
        self.group_input.setMinimumWidth(150)
        
        self.add_button = QPushButton("Добавить")
        self.add_button.setMinimumWidth(120)
        self.add_button.setStyleSheet("background-color: #ff8aa5;")
        self.add_button.clicked.connect(self.add_student)
        
        layout.addWidget(QLabel("ФИО:"))
        layout.addWidget(self.name_input)
        layout.addWidget(QLabel("Возраст:"))
        layout.addWidget(self.age_input)
        layout.addWidget(QLabel("Группа:"))
        layout.addWidget(self.group_input)
        layout.addStretch()
        layout.addWidget(self.add_button)
        
        group.setLayout(layout)
        return group
        
    def create_control_panel(self):
        """Создание панели управления"""
        group = QGroupBox("Управление")
        
        layout = QHBoxLayout()
        layout.setSpacing(15)
        
        self.delete_button = QPushButton("Удалить")
        self.delete_button.setMinimumWidth(120)
        self.delete_button.setStyleSheet("background-color: #ff8aa5;")
        self.delete_button.clicked.connect(self.delete_student)
        
        self.clear_button = QPushButton("Очистить всё")
        self.clear_button.setMinimumWidth(120)
        self.clear_button.setStyleSheet("background-color: #ffa0b5;")
        self.clear_button.clicked.connect(self.clear_table)
        
        self.export_button = QPushButton("Excel")
        self.export_button.setMinimumWidth(120)
        self.export_button.setStyleSheet("background-color: #ffb6c1;")
        self.export_button.clicked.connect(self.export_to_excel)
        
        if self.user.role == ROLE_ADMIN:
            self.users_button = QPushButton("Пользователи")
            self.users_button.setMinimumWidth(120)
            self.users_button.setStyleSheet("background-color: #d45d79; color: white;")
            self.users_button.clicked.connect(lambda: self.tab_widget.setCurrentIndex(1))
            layout.addWidget(self.users_button)
        
        # Котик и факты (всё на своих местах)
        cat_layout = QHBoxLayout()
        cat_layout.setSpacing(8)
        
        # Сам котик
        self.cat_label = QLabel()
        self.cat_label.setFixedSize(60, 60)
        self.cat_label.setStyleSheet("""
            QLabel {
                background-color: #ffb6c1;
                border: 3px solid #8b3a4a;
                border-radius: 30px;
                padding: 5px;
                font-size: 40px;
            }
            QLabel:hover {
                background-color: #ff8aa5;
            }
        """)
        self.cat_label.setAlignment(Qt.AlignCenter)
        self.cat_label.setText("🐱")  # Обычный котик
        self.cat_label.mousePressEvent = self.pet_cat
        
        # Пузырёк с фактом
        self.fact_bubble = QLabel("")
        self.fact_bubble.setFixedHeight(50)
        self.fact_bubble.setMinimumWidth(300)
        self.fact_bubble.setMaximumWidth(500)
        self.fact_bubble.setStyleSheet("""
            QLabel {
                background-color: white;
                color: #8b3a4a;
                border: 2px solid #ffb6c1;
                border-radius: 25px;
                padding: 8px 15px;
                font-size: 12px;
                font-style: italic;
            }
        """)
        self.fact_bubble.setWordWrap(True)
        self.fact_bubble.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.fact_bubble.hide()  # Скрыт по умолчанию
        self.fact_timer = None   # Для управления таймером
        
        # Счётчик
        self.cat_counter_label = QLabel("0")
        self.cat_counter_label.setFixedSize(40, 40)
        self.cat_counter_label.setStyleSheet("""
            QLabel {
                color: #8b3a4a;
                font-size: 16px;
                font-weight: bold;
                background-color: #ffe4e9;
                border: 2px solid #ffb6c1;
                border-radius: 20px;
                padding: 5px;
            }
        """)
        self.cat_counter_label.setAlignment(Qt.AlignCenter)
        
        cat_layout.addWidget(self.cat_label)
        cat_layout.addWidget(self.fact_bubble)
        cat_layout.addWidget(self.cat_counter_label)
        
        layout.addWidget(self.delete_button)
        layout.addWidget(self.clear_button)
        layout.addStretch()
        layout.addLayout(cat_layout)
        layout.addWidget(self.export_button)
        
        group.setLayout(layout)
        return group


    def update_cat_face(self, mood="normal"):
        """Обновление выражения мордочки кота"""
        if mood == "normal":
            self.cat_label.setText("🐱")
        elif mood == "happy":
            self.cat_label.setText("😸")
        elif mood == "super_happy":
            self.cat_label.setText("😺")
        elif mood == "sleepy":
            self.cat_label.setText("😴")
        elif mood == "angry":
            self.cat_label.setText("😾")
        elif mood == "love":
            self.cat_label.setText("😻")
        elif mood == "thinking":
            self.cat_label.setText("🐱")
        elif mood == "expert":
            self.cat_label.setText("🐱")

    def get_random_fact(self):
        """Возвращает случайный интересный факт"""
        facts = [
            "В Японии есть остров, населённый только кроликами.",
            "Осьминоги имеют три сердца и голубую кровь.",
            "Бананы радиоактивны из-за содержания калия-40.",
            "Коровы имеют лучших друзей и впадают в стресс при разлуке.",
            "Облака весят как 80 слонов (в среднем).",
            "В Австралии живёт больше верблюдов, чем в Египте.",
            "Мёд никогда не портится. Найден мёд 3000-летней давности.",
            "У улиток около 25 000 зубов.",
            "Самый длинный полёт курицы длился 13 секунд.",
            "Жирафы спят всего 30 минут в день.",
            "Кошки не чувствуют сладкого вкуса.",
            "Собаки понимают до 250 слов и жестов.",
            "Дельфины дают друг другу имена.",
            "Слоны — единственные млекопитающие, которые не умеют прыгать.",
            "Ленивцы могут задерживать дыхание дольше дельфинов (до 40 мин).",
            "У белых медведей чёрная кожа.",
            "Летучие мыши всегда поворачивают налево при вылете из пещеры.",
            "Зебры не могут видеть оранжевый цвет.",
            "Колибри — единственные птицы, летающие задом наперёд.",
            "Муравьи никогда не спят.",
            "Тигры имеют полосатую кожу, а не только шерсть.",
            "В Антарктиде есть водопад Кровавый (красный от оксида железа).",
            "На Венере сутки длиннее года.",
            "На Юпитере и Сатурне идут алмазные дожди.",
            "В космосе есть облако спирта объёмом в миллиарды литров.",
            "Следы на Луне останутся на миллионы лет (нет ветра).",
            "Млечный Путь пахнет ромом и малиной.",
            "Каждый год Луна отдаляется от Земли на 4 см.",
            "Солнце составляет 99.86% массы всей Солнечной системы.",
            "Человеческий желудок каждые 3-4 дня создаёт новую слизистую.",
            "Сердце создаёт давление, способное выплеснуть кровь на 9 метров.",
            "Кости человека прочнее стали.",
            "Младенцы рождаются без коленных чашечек.",
            "За жизнь человек производит слюны на 2 бассейна.",
            "Площадь лёгких человека равна теннисному корту.",
            "Глаз различает до 10 миллионов цветов.",
            "Во сне ты сжигаешь больше калорий, чем при просмотре ТВ.",
            "Отпечаток языка уникален, как и отпечатки пальцев.",
            "Человек светится в темноте, но в 1000 раз слабее видимости.",
            "В твоём теле достаточно железа, чтобы сделать гвоздь длиной 7 см.",
            "За всю жизнь сердце перекачивает 1.5 млн баррелей крови.",
            "Нервные импульсы в мозге движутся со скоростью 270 км/ч.",
            "Ты не можешь пощекотать сам себя.",
            "Во Франции можно жениться на мёртвом человеке.",
            "В Швейцарии запрещено держать одну морскую свинку.",
            "В Японии более 200 вандальных профессий (чинят вещи).",
            "В Гонконге запрещено кормить голубей (штраф $15 000).",
            "В Испании есть фестиваль, где бросают томаты друг в друга.",
            "В Индии есть деревня, где все дома синие (отпугивают комаров)."
        ]
        return random.choice(facts)
    
    def show_fact(self, fact):
        """Показывает факт в пузырьке и автоматически скрывает"""
        # Отменяем предыдущий таймер, если он был
        if hasattr(self, 'fact_timer') and self.fact_timer:
            self.fact_timer.stop()
        
        self.fact_bubble.setText(fact)
        self.fact_bubble.show()
        
        # Создаём новый таймер
        self.fact_timer = QTimer()
        self.fact_timer.setSingleShot(True)
        self.fact_timer.timeout.connect(self.fact_bubble.hide)
        self.fact_timer.start(7000)  # 7 секунд (было 5)

    def pet_cat(self, event):
        """Погладить котика и получить факт"""
        self.cat_counter += 1
        self.cat_counter_label.setText(str(self.cat_counter))
        
        # Разные реакции и факты в зависимости от счётчика
        if self.cat_counter % 10 == 0:
            self.update_cat_face("expert")
            fact = "Котик-эксперт: " + self.get_random_fact()
            self.show_fact(fact)
            QTimer.singleShot(2000, lambda: self.update_cat_face("normal"))
        elif self.cat_counter % 5 == 0:
            self.update_cat_face("thinking")
            fact = "Хм... " + self.get_random_fact()
            self.show_fact(fact)
            QTimer.singleShot(1500, lambda: self.update_cat_face("normal"))
        elif self.cat_counter == 1:
            self.update_cat_face("happy")
            fact = "Мяу! Я знаю много секретов. Жми ещё!"
            self.show_fact(fact)
            QTimer.singleShot(1000, lambda: self.update_cat_face("normal"))
        elif random.random() < 0.2:  # 20% шанс на случайный факт
            self.update_cat_face("thinking")
            fact = self.get_random_fact()
            self.show_fact(fact)
            QTimer.singleShot(1500, lambda: self.update_cat_face("normal"))
        else:
            self.update_cat_face("happy")
            QTimer.singleShot(500, lambda: self.update_cat_face("normal"))
        
        # Иногда показываем факт просто так (10% шанс)
        if random.random() < 0.1:
            QTimer.singleShot(2000, lambda: self.show_fact(self.get_random_fact()))
    
    def show_cat_message(self, message):
        """Показать сообщение от котика"""
        msg = QMessageBox(self)
        msg.setWindowTitle("Котик говорит")
        msg.setText(message)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #fff0f5;
            }
            QLabel {
                color: #8b3a4a;
                font-size: 14px;
                min-width: 250px;
            }
            QPushButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                border: none;
                border-radius: 15px;
                padding: 8px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ff8aa5;
            }
        """)
        msg.exec_()
    
    def open_student_profile(self, row, col):
        from views.student_profile import StudentProfileDialog
        from controllers.auth_controller import AuthController
        
        student_id = int(self.table.item(row, 0).text())
        student_data = self.db.get_student_by_id(student_id)
        
        if not student_data:
            QMessageBox.warning(self, "Ошибка", "Не удалось загрузить данные студента")
            return
        
        if self.user.role == ROLE_VIEWER:
            auth = AuthController()
            
            login, ok = QInputDialog.getText(self, "Доступ к личному делу", "Введите логин:")
            if not ok or not login:
                return
            
            password, ok = QInputDialog.getText(self, "Доступ к личному делу", "Введите пароль:", QLineEdit.Password)
            if not ok or not password:
                return
            
            success, _ = auth.login(login, password)
            if not success:
                QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")
                return
        
        dialog = StudentProfileDialog(student_data, self.user.role, self.db, self, student_id)
        if dialog.exec_() == QDialog.Accepted:
            self.load_students()
    
    def apply_role_restrictions(self):
        if self.user.role in [ROLE_ADMIN, ROLE_EDITOR]:
            self.delete_button.setVisible(True)
            self.clear_button.setVisible(True)
            if hasattr(self, 'input_group'):
                self.input_group.setVisible(True)
            self.table.setEditTriggers(QTableWidget.DoubleClicked | QTableWidget.EditKeyPressed)
        else:
            self.delete_button.setVisible(False)
            self.clear_button.setVisible(False)
            if hasattr(self, 'input_group'):
                self.input_group.setVisible(False)
            self.table.setEditTriggers(QTableWidget.NoEditTriggers)
    
    def add_student(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "Нет прав!")
            return
        
        name_parts = self.name_input.text().strip().split()
        last_name = name_parts[0] if len(name_parts) > 0 else ""
        first_name = name_parts[1] if len(name_parts) > 1 else ""
        middle_name = name_parts[2] if len(name_parts) > 2 else ""
        
        age = self.age_input.text().strip()
        group = self.group_input.currentText()
        
        if not last_name or not first_name or not age:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return
        
        if not age.isdigit():
            QMessageBox.warning(self, "Ошибка", "Возраст должен быть числом!")
            return
        
        try:
            data = {
                'last_name': last_name,
                'first_name': first_name,
                'middle_name': middle_name,
                'age': int(age),
                'group': group
            }
            
            student_id = self.db.add_student(data)
            
            full_name = f"{last_name} {first_name} {middle_name}".strip()
            login_base = f"{last_name.lower()}_{first_name[0].lower()}" if first_name else last_name.lower()
            
            login = login_base
            counter = 1
            while self.auth_controller.get_user_by_username(login):
                login = f"{login_base}{counter}"
                counter += 1
            
            password = self.generate_random_password()
            
            self.auth_controller.register(full_name, login, password, role=ROLE_VIEWER)
            
            self.load_students()
            self.refresh_student_passwords()
            
            self.name_input.clear()
            self.age_input.clear()
            
            QMessageBox.information(
                self, "Успех", 
                f"Студент добавлен!\n\n"
                f"Логин для доступа: {login}\n"
                f"Пароль: {password}"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить студента:\n{str(e)}")
    
    def delete_student(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "Нет прав!")
            return
        
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите строку!")
            return
        
        student_id = int(self.table.item(row, 0).text())
        student_name = self.table.item(row, 1).text()
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            f"Удалить студента {student_name} и его пароль?", 
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.db.delete_student(student_id)
            
            for user in self.auth_controller.get_all_users():
                if user.full_name == student_name and user.role == ROLE_VIEWER:
                    self.auth_controller.delete_user(user.id)
                    break
            
            self.load_students()
            self.refresh_student_passwords()
    
    def clear_table(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "Нет прав!")
            return

        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "Ошибка", "Таблица пуста!")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Удалить ВСЕ записи?\n\n"
            "ВНИМАНИЕ: Также будут удалены все пароли студентов!",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            students_to_delete = []
            for row in range(self.table.rowCount()):
                student_id = int(self.table.item(row, 0).text())
                student_name = self.table.item(row, 1).text()
                students_to_delete.append((student_id, student_name))
            
            for student_id, student_name in students_to_delete:
                self.db.delete_student(student_id)
                
                for user in self.auth_controller.get_all_users():
                    if user.full_name == student_name and user.role == ROLE_VIEWER:
                        self.auth_controller.delete_user(user.id)
                        break
            
            self.load_students()
            self.refresh_student_passwords()
            QMessageBox.information(self, "Успех", "Таблица и пароли очищены!")
    
    def export_to_excel(self):
        """Экспорт таблицы в Excel"""
        try:
            import pandas as pd
        except ImportError:
            QMessageBox.critical(
                self, "Ошибка", 
                "Библиотека pandas не установлена.\n"
                "Установите: pip install pandas openpyxl"
            )
            return
        
        path, _ = QFileDialog.getSaveFileName(self, "Сохранить файл", "students.xlsx", "Excel (*.xlsx)")
        if path:
            try:
                data = []
                for row in range(self.table.rowCount()):
                    row_data = []
                    for col in range(1, self.table.columnCount()):
                        item = self.table.item(row, col)
                        row_data.append(item.text() if item else "")
                    data.append(row_data)
                
                df = pd.DataFrame(data, columns=["ФИО", "Возраст", "Группа"])
                df.to_excel(path, index=False, engine='openpyxl')
                QMessageBox.information(self, "Успех", f"Данные сохранены в файл:\n{path}")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл:\n{str(e)}")
    
    def logout(self):
        """Выход из системы"""
        reply = QMessageBox.question(self, "Подтверждение", "Выйти из системы?", QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.close()
      
