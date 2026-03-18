from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QMessageBox, QFileDialog, QLineEdit, QLabel, 
                             QGroupBox, QHeaderView, QFrame, QTabWidget,
                             QComboBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from models.constants import ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER

class MainWindow(QMainWindow):
    def __init__(self, user, auth_controller):
        super().__init__()
        self.user = user
        self.auth_controller = auth_controller
        self.setWindowTitle(f"Редактор таблиц - {user.full_name}")
        self.setGeometry(100, 100, 1000, 700)
        
        # Устанавливаем розовый стиль
        self.setStyleSheet("""
            QMainWindow {
                background-color: #fff0f5;
            }
            QTabWidget::pane {
                border: 2px solid #ffb6c1;
                border-radius: 10px;
                background-color: #fff9fb;
            }
            QTabBar::tab {
                background-color: #ffb6c1;
                color: #8b3a4a;
                padding: 10px 20px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: #ff8aa5;
            }
            QTabBar::tab:hover {
                background-color: #ffa0b5;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #ffb6c1;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #fff9fb;
                color: #d45d79;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 10px 0 10px;
                color: #d45d79;
            }
            QPushButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                border: none;
                padding: 8px 16px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #ffa0b5;
            }
            QPushButton:pressed {
                background-color: #ff8aa5;
            }
            QPushButton:disabled {
                background-color: #ffe4e9;
                color: #cc99a8;
            }
            QLineEdit {
                padding: 8px;
                border: 2px solid #ffb6c1;
                border-radius: 8px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #ff69b4;
            }
            QTableWidget {
                background-color: white;
                gridline-color: #ffb6c1;
                selection-background-color: #ffb6c1;
                selection-color: #8b3a4a;
                alternate-background-color: #fff9fb;
            }
            QHeaderView::section {
                background-color: #ffb6c1;
                color: #8b3a4a;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 13px;
            }
            QStatusBar {
                background-color: #ffe4e9;
                color: #d45d79;
            }
            QLabel {
                color: #d45d79;
            }
            QFrame {
                background-color: #ffb6c1;
                border-radius: 8px;
            }
            QComboBox {
                padding: 5px;
                border: 2px solid #ffb6c1;
                border-radius: 5px;
                background-color: white;
            }
        """)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Верхняя панель с информацией о пользователе
        top_panel = self.create_top_panel()
        main_layout.addLayout(top_panel)
        
        # Создаем вкладки
        self.tab_widget = QTabWidget()
        
        # Вкладка с таблицей
        self.table_tab = QWidget()
        self.setup_table_tab()
        self.tab_widget.addTab(self.table_tab, "Редактор таблиц")
        
        # Вкладка управления пользователями (только для админа)
        if self.user.role == ROLE_ADMIN:
            self.users_tab = QWidget()
            self.setup_users_tab()
            self.tab_widget.addTab(self.users_tab, "Управление пользователями")
        
        main_layout.addWidget(self.tab_widget)
        
        # Применяем права доступа
        self.apply_role_restrictions()
        
        self.statusBar().showMessage(f"Всего записей: {self.table.rowCount()} | Роль: {self.user.role}")
    
    def create_top_panel(self):
        """Создание верхней панели с информацией о пользователе"""
        layout = QHBoxLayout()
        
        # Информация о пользователе
        info_frame = QFrame()
        info_layout = QHBoxLayout(info_frame)
        info_layout.setContentsMargins(15, 8, 15, 8)
        
        user_info = QLabel(f"{self.user.full_name} | {self.user.role}")
        user_info.setStyleSheet("color: #8b3a4a; font-weight: bold; font-size: 14px;")
        
        info_layout.addWidget(user_info)
        info_layout.addStretch()
        
        # Кнопка выхода
        self.logout_button = QPushButton("Выйти")
        self.logout_button.setStyleSheet("""
            QPushButton {
                background-color: #ff8aa5;
                color: #8b3a4a;
                padding: 8px 20px;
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
        """Настройка вкладки с таблицей"""
        layout = QVBoxLayout(self.table_tab)
        layout.setSpacing(15)
        
        # Панель добавления записи (скрыта для наблюдателя)
        self.input_group = self.create_input_panel()
        if self.user.role != ROLE_VIEWER:
            layout.addWidget(self.input_group)
        
        # Таблица
        self.create_table()
        layout.addWidget(self.table)
        
        # Панель управления
        control_group = self.create_control_panel()
        layout.addWidget(control_group)
    
    def setup_users_tab(self):
        """Настройка вкладки управления пользователями (только для админа)"""
        layout = QVBoxLayout(self.users_tab)
        layout.setSpacing(15)
        
        # Заголовок
        title = QLabel("Управление пользователями системы")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: #d45d79; margin: 10px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Таблица пользователей
        self.users_table = QTableWidget()
        self.users_table.setColumnCount(4)
        self.users_table.setHorizontalHeaderLabels(["ID", "Полное имя", "Логин", "Роль"])
        self.users_table.horizontalHeader().setStretchLastSection(True)
        self.users_table.setAlternatingRowColors(True)
        self.users_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        # Заполняем таблицу пользователей
        self.refresh_users_table()
        
        layout.addWidget(self.users_table)
        
        # Панель управления пользователями
        control_layout = QHBoxLayout()
        
        self.refresh_users_btn = QPushButton("Обновить список")
        self.refresh_users_btn.clicked.connect(self.refresh_users_table)
        
        self.delete_user_btn = QPushButton("Удалить пользователя")
        self.delete_user_btn.setStyleSheet("background-color: #ff8aa5;")
        self.delete_user_btn.clicked.connect(self.delete_selected_user)
        
        control_layout.addWidget(self.refresh_users_btn)
        control_layout.addStretch()
        control_layout.addWidget(self.delete_user_btn)
        
        layout.addLayout(control_layout)
    
    def refresh_users_table(self):
        """Обновление таблицы пользователей"""
        users = self.auth_controller.get_all_users()
        
        self.users_table.setRowCount(len(users))
        
        for row, user in enumerate(users):
            # ID
            id_item = QTableWidgetItem(str(user['id']))
            id_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 0, id_item)
            
            # Полное имя
            name_item = QTableWidgetItem(user['full_name'])
            name_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 1, name_item)
            
            # Логин
            login_item = QTableWidgetItem(user['username'])
            login_item.setTextAlignment(Qt.AlignCenter)
            self.users_table.setItem(row, 2, login_item)
            
            # Роль (с возможностью изменения для админа)
            role_combo = QComboBox()
            role_combo.addItems([ROLE_ADMIN, ROLE_EDITOR, ROLE_VIEWER])
            role_combo.setCurrentText(user['role'])
            
            # Не даем админу менять свою роль или роль последнего админа
            if user['username'] == self.user.username:
                role_combo.setEnabled(False)
                role_combo.setToolTip("Вы не можете изменить свою роль")
            elif user['role'] == ROLE_ADMIN and self.count_admins() <= 1:
                role_combo.setEnabled(False)
                role_combo.setToolTip("Нельзя изменить роль последнего администратора")
            else:
                role_combo.currentTextChanged.connect(
                    lambda text, u=user: self.change_user_role(u, text)
                )
            
            self.users_table.setCellWidget(row, 3, role_combo)
    
    def count_admins(self):
        """Подсчет количества администраторов"""
        count = 0
        for user in self.auth_controller.get_all_users():
            if user['role'] == ROLE_ADMIN:
                count += 1
        return count
    
    def change_user_role(self, user, new_role):
        """Изменение роли пользователя"""
        reply = QMessageBox.question(
            self, "Подтверждение",
            f"Изменить роль пользователя {user['full_name']} с '{user['role']}' на '{new_role}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            success, message = self.auth_controller.change_user_role(user['id'], new_role)
            if success:
                QMessageBox.information(self, "Успех", message)
                self.refresh_users_table()
            else:
                QMessageBox.warning(self, "Ошибка", message)
                self.refresh_users_table()
        else:
            self.refresh_users_table()
    
    def delete_selected_user(self):
        """Удаление выбранного пользователя"""
        current_row = self.users_table.currentRow()
        
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите пользователя для удаления!")
            return
        
        # Получаем данные пользователя
        user_id = int(self.users_table.item(current_row, 0).text())
        username = self.users_table.item(current_row, 2).text()
        
        # Не даем удалить себя
        if username == self.user.username:
            QMessageBox.warning(self, "Ошибка", "Вы не можете удалить себя!")
            return
        
        # Не даем удалить последнего админа
        user_role = None
        for user in self.auth_controller.get_all_users():
            if user['id'] == user_id:
                user_role = user['role']
                break
        
        if user_role == ROLE_ADMIN and self.count_admins() <= 1:
            QMessageBox.warning(self, "Ошибка", "Нельзя удалить последнего администратора!")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение",
            f"Вы уверены, что хотите удалить пользователя {username}?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            success, message = self.auth_controller.delete_user(user_id)
            if success:
                QMessageBox.information(self, "Успех", message)
                self.refresh_users_table()
            else:
                QMessageBox.warning(self, "Ошибка", message)
    
    def create_input_panel(self):
        """Создание панели ввода данных"""
        group = QGroupBox("Добавление новой записи")
        
        layout = QHBoxLayout()
        layout.setSpacing(15)
        
        # Поля ввода
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Введите имя")
        self.name_input.setMinimumWidth(200)
        
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Введите возраст")
        self.age_input.setMinimumWidth(150)
        
        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("Введите город")
        self.city_input.setMinimumWidth(200)
        
        # Кнопка добавления
        self.add_button = QPushButton("Добавить")
        self.add_button.setStyleSheet("""
            QPushButton {
                background-color: #ff8aa5;
                padding: 8px 20px;
            }
            QPushButton:hover {
                background-color: #ff7595;
            }
        """)
        self.add_button.clicked.connect(self.add_row)
        
        # Метки
        name_label = QLabel("Имя:")
        name_label.setStyleSheet("font-weight: bold;")
        
        age_label = QLabel("Возраст:")
        age_label.setStyleSheet("font-weight: bold;")
        
        city_label = QLabel("Город:")
        city_label.setStyleSheet("font-weight: bold;")
        
        layout.addWidget(name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(age_label)
        layout.addWidget(self.age_input)
        layout.addWidget(city_label)
        layout.addWidget(self.city_input)
        layout.addStretch()
        layout.addWidget(self.add_button)
        
        group.setLayout(layout)
        return group
    
    def create_table(self):
        """Создание таблицы"""
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Имя", "Возраст", "Город"])
        self.fill_table_with_example_data()
        
        # Настройка таблицы
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setShowGrid(True)
        self.table.setMinimumHeight(300)
    
    def create_control_panel(self):
        """Создание панели управления"""
        group = QGroupBox("Управление таблицей")
        
        layout = QHBoxLayout()
        layout.setSpacing(15)
        
        # Кнопки
        self.edit_button = QPushButton("Редактировать")
        self.edit_button.setStyleSheet("background-color: #ffb6c1;")
        self.edit_button.clicked.connect(self.edit_row)
        
        self.delete_button = QPushButton("Удалить")
        self.delete_button.setStyleSheet("background-color: #ff8aa5;")
        self.delete_button.clicked.connect(self.delete_row)
        
        self.clear_button = QPushButton("Очистить всё")
        self.clear_button.setStyleSheet("background-color: #ffa0b5;")
        self.clear_button.clicked.connect(self.clear_table)
        
        self.export_button = QPushButton("Выгрузить в Excel")
        self.export_button.setStyleSheet("background-color: #ffb6c1;")
        self.export_button.clicked.connect(self.export_to_excel)
        
        layout.addWidget(self.edit_button)
        layout.addWidget(self.delete_button)
        layout.addWidget(self.clear_button)
        layout.addStretch()
        layout.addWidget(self.export_button)
        
        group.setLayout(layout)
        return group
    
    def fill_table_with_example_data(self):
        data = [
            ["Федоренко Полина", "18", "Ярцево"],
            ["Александра Малышева", "30", "Санкт-Петербург"],
            ["Анна Сидорова", "20", "Казань"],
            ["Тимофей Бухмиллер", "19", "Красноярск"],
            ["Алексей Лугов", "22", "Новосибирск"]
        ]
        
        self.table.setRowCount(len(data))
        
        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(row, col, item)
    
    def apply_role_restrictions(self):
        """Применение ограничений в зависимости от роли"""
        if self.user.role == ROLE_ADMIN:
            # Админ имеет доступ ко всем функциям
            self.edit_button.setVisible(True)
            self.delete_button.setVisible(True)
            self.clear_button.setVisible(True)
            if hasattr(self, 'input_group'):
                self.input_group.setVisible(True)
            self.table.setEditTriggers(QTableWidget.DoubleClicked | QTableWidget.EditKeyPressed)
            
        elif self.user.role == ROLE_EDITOR:
            # Редактор работает только с таблицей, без управления пользователями
            self.edit_button.setVisible(True)
            self.delete_button.setVisible(True)
            self.clear_button.setVisible(True)
            if hasattr(self, 'input_group'):
                self.input_group.setVisible(True)
            self.table.setEditTriggers(QTableWidget.DoubleClicked | QTableWidget.EditKeyPressed)
            
        elif self.user.role == ROLE_VIEWER:
            # Наблюдатель только просматривает
            self.edit_button.setVisible(False)
            self.delete_button.setVisible(False)
            self.clear_button.setVisible(False)
            if hasattr(self, 'input_group'):
                self.input_group.setVisible(False)
            self.table.setEditTriggers(QTableWidget.NoEditTriggers)
    
    def add_row(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "У вас нет прав для добавления записей!")
            return
        
        name = self.name_input.text().strip()
        age = self.age_input.text().strip()
        city = self.city_input.text().strip()
        
        if not name or not age or not city:
            QMessageBox.warning(self, "Предупреждение", "Заполните все поля!")
            return
        
        if not age.isdigit():
            QMessageBox.warning(self, "Предупреждение", "Возраст должен быть числом!")
            return
        
        current_row = self.table.rowCount()
        self.table.insertRow(current_row)
        
        self.table.setItem(current_row, 0, QTableWidgetItem(name))
        self.table.setItem(current_row, 1, QTableWidgetItem(age))
        self.table.setItem(current_row, 2, QTableWidgetItem(city))
        
        self.name_input.clear()
        self.age_input.clear()
        self.city_input.clear()
        
        self.statusBar().showMessage(f"Всего записей: {self.table.rowCount()} | Роль: {self.user.role}")
        QMessageBox.information(self, "Успех", "Запись успешно добавлена!")
    
    def edit_row(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "У вас нет прав для редактирования записей!")
            return
        
        current_row = self.table.currentRow()
        
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите строку для редактирования!")
            return
        
        current_name = self.table.item(current_row, 0).text() if self.table.item(current_row, 0) else ""
        current_age = self.table.item(current_row, 1).text() if self.table.item(current_row, 1) else ""
        current_city = self.table.item(current_row, 2).text() if self.table.item(current_row, 2) else ""
        
        self.name_input.setText(current_name)
        self.age_input.setText(current_age)
        self.city_input.setText(current_city)
        
        reply = QMessageBox.question(self, "Подтверждение", 
                                    "Измените данные в полях ввода и нажмите OK",
                                    QMessageBox.Ok | QMessageBox.Cancel)
        
        if reply == QMessageBox.Ok:
            new_name = self.name_input.text().strip()
            new_age = self.age_input.text().strip()
            new_city = self.city_input.text().strip()
            
            if not new_name or not new_age or not new_city:
                QMessageBox.warning(self, "Предупреждение", "Поля не могут быть пустыми!")
                return
            
            if not new_age.isdigit():
                QMessageBox.warning(self, "Предупреждение", "Возраст должен быть числом!")
                return
            
            self.table.setItem(current_row, 0, QTableWidgetItem(new_name))
            self.table.setItem(current_row, 1, QTableWidgetItem(new_age))
            self.table.setItem(current_row, 2, QTableWidgetItem(new_city))
            
            self.name_input.clear()
            self.age_input.clear()
            self.city_input.clear()
            
            QMessageBox.information(self, "Успех", "Запись успешно обновлена!")
    
    def delete_row(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "У вас нет прав для удаления записей!")
            return
        
        current_row = self.table.currentRow()
        
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите строку для удаления!")
            return
        
        name = self.table.item(current_row, 0).text() if self.table.item(current_row, 0) else ""
        
        reply = QMessageBox.question(self, "Подтверждение", 
                                    f"Удалить запись '{name}'?",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.table.removeRow(current_row)
            self.statusBar().showMessage(f"Всего записей: {self.table.rowCount()} | Роль: {self.user.role}")
            QMessageBox.information(self, "Успех", "Запись успешно удалена!")
    
    def clear_table(self):
        if self.user.role not in [ROLE_ADMIN, ROLE_EDITOR]:
            QMessageBox.warning(self, "Доступ запрещен", "У вас нет прав для очистки таблицы!")
            return
        
        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "Предупреждение", "Таблица уже пуста!")
            return
        
        reply = QMessageBox.question(self, "Подтверждение", 
                                    "Вы уверены, что хотите удалить ВСЕ записи?",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.table.setRowCount(0)
            self.statusBar().showMessage(f"Всего записей: {self.table.rowCount()} | Роль: {self.user.role}")
            QMessageBox.information(self, "Успех", "Таблица очищена!")
    
    def export_to_excel(self):
        try:
            import pandas as pd
            file_path, _ = QFileDialog.getSaveFileName(self, "Сохранить файл", "table_export.xlsx", "Excel Files (*.xlsx)")
            
            if file_path:
                data = []
                headers = ["Имя", "Возраст", "Город"]
                
                for row in range(self.table.rowCount()):
                    row_data = []
                    for col in range(self.table.columnCount()):
                        item = self.table.item(row, col)
                        row_data.append(item.text() if item else "")
                    data.append(row_data)
                
                df = pd.DataFrame(data, columns=headers)
                df.to_excel(file_path, index=False, engine='openpyxl')
                
                QMessageBox.information(self, "Успех", f"Данные сохранены в файл:\n{file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка при сохранении:\n{str(e)}")
    
    def logout(self):
        reply = QMessageBox.question(self, "Подтверждение", 
                                    "Вы действительно хотите выйти?",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.close()