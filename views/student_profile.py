from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QLineEdit, QTextEdit, QComboBox,
                             QTableWidget, QTableWidgetItem, QMessageBox,
                             QFileDialog, QGroupBox, QFormLayout, QSpinBox,
                             QTabWidget, QWidget, QDateEdit, QScrollArea,
                             QSizePolicy, QInputDialog)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QPixmap, QFont
from models.constants import STUDENT_STATUS
import os
import shutil
from datetime import datetime

class StudentProfileDialog(QDialog):
    def __init__(self, student_data, user_role, db, parent=None, student_id=None):
        super().__init__(parent)
        self.student_data = student_data
        self.user_role = user_role
        self.db = db
        self.student_id = student_id if student_id else (student_data[0] if student_data else None)
        self.photo_path = None
        self.documents_paths = []
        self.documents_ids = []
        
        # Получаем имя студента для заголовка
        if student_data and len(student_data) > 1:
            student_name = f"{student_data[1]} {student_data[2]}".strip()
        else:
            student_name = "Студент"
        
        self.setWindowTitle(f"Личное дело - {student_name}")
        self.setMinimumSize(1100, 800)
        
        # Создаем папки для файлов
        os.makedirs("student_photos", exist_ok=True)
        os.makedirs("student_documents", exist_ok=True)
        
        self.init_ui()
        self.load_existing_data()
    
    def load_existing_data(self):
        """Загрузка существующих данных из БД"""
        if self.student_id:
            # Загружаем данные студента
            student = self.db.get_student_by_id(self.student_id)
            if student:
                # Заполняем поля
                self.last_name.setText(student[1] or "")
                self.first_name.setText(student[2] or "")
                self.middle_name.setText(student[3] or "")
                self.age.setValue(student[4] or 0)
                
                # Дата рождения
                if student[7]:
                    try:
                        date_parts = student[7].split('-')
                        if len(date_parts) == 3:
                            self.birth_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
                    except:
                        pass
                
                self.birth_place.setText(student[8] or "")
                self.nationality.setText(student[9] or "")
                self.inn.setText(student[10] or "")
                self.snils.setText(student[11] or "")
                self.phone.setText(student[12] or "")
                self.email.setText(student[13] or "")
                self.address.setText(student[14] or "")
                self.registration.setText(student[15] or "")
                self.parent_phone.setText(student[16] or "")
                self.parent_info.setText(student[17] or "")
                
                # Статус обучения
                status_index = self.status_combo.findData(student[18])
                if status_index >= 0:
                    self.status_combo.setCurrentIndex(status_index)
                
                self.course.setValue(student[19] or 1)
                self.group.setText(student[5] or "")
                self.faculty.setText(student[20] or "")
                self.specialty.setText(student[21] or "")
                
                # Форма обучения
                edu_form_index = self.edu_form.findText(student[22] or "")
                if edu_form_index >= 0:
                    self.edu_form.setCurrentIndex(edu_form_index)
                
                # Основа обучения
                edu_base_index = self.edu_base.findText(student[23] or "")
                if edu_base_index >= 0:
                    self.edu_base.setCurrentIndex(edu_base_index)
                
                # Даты
                if student[24]:
                    try:
                        date_parts = student[24].split('-')
                        if len(date_parts) == 3:
                            self.enroll_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
                    except:
                        pass
                
                if student[25]:
                    try:
                        date_parts = student[25].split('-')
                        if len(date_parts) == 3:
                            self.grad_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
                    except:
                        pass
                
                # Фото
                if student[6]:
                    self.photo_path = student[6]
                    if os.path.exists(student[6]):
                        pixmap = QPixmap(student[6])
                        if not pixmap.isNull():
                            pixmap = pixmap.scaled(300, 350, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                            self.photo_label.setPixmap(pixmap)
                            self.photo_label.setText("")
            
            # Загружаем паспорт
            passport = self.db.get_passport(self.student_id)
            if passport:
                self.passport_series.setText(passport[2] or "")
                self.passport_number.setText(passport[3] or "")
                self.passport_issued.setText(passport[4] or "")
                if passport[5]:
                    try:
                        date_parts = passport[5].split('-')
                        if len(date_parts) == 3:
                            self.passport_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
                    except:
                        pass
                self.passport_code.setText(passport[6] or "")
            
            # Загружаем документы
            self.load_documents()
    
    def load_documents(self):
        """Загрузка документов из БД"""
        if self.student_id:
            documents = self.db.get_documents(self.student_id)
            self.documents_paths = []
            self.documents_ids = []
            self.docs_list.setRowCount(0)
            
            for doc in documents:
                doc_id, filename, file_path, upload_date = doc
                row = self.docs_list.rowCount()
                self.docs_list.insertRow(row)
                
                self.docs_list.setItem(row, 0, QTableWidgetItem(filename))
                self.docs_list.setItem(row, 1, QTableWidgetItem(str(upload_date) if upload_date else ""))
                
                view_btn = QPushButton("Открыть")
                view_btn.setMaximumWidth(80)
                view_btn.clicked.connect(lambda checked, r=row: self.view_document_at_row(r))
                self.docs_list.setCellWidget(row, 2, view_btn)
                
                self.documents_paths.append(file_path)
                self.documents_ids.append(doc_id)
    
    def init_ui(self):
        # Главный скролл для всего окна
        main_scroll = QScrollArea()
        main_scroll.setWidgetResizable(True)
        main_scroll.setStyleSheet("QScrollArea { border: none; }")
        
        scroll_content = QWidget()
        main_layout = QVBoxLayout(scroll_content)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Вкладки
        tabs = QTabWidget()
        tabs.setMinimumHeight(600)
        
        tab_font = QFont("Segoe UI", 12)
        tabs.setFont(tab_font)
        
        # Основная информация
        main_tab = self.create_main_tab()
        tabs.addTab(main_tab, "Основная информация")
        
        # Документы
        docs_tab = self.create_documents_tab()
        tabs.addTab(docs_tab, "Документы")
        
        # Место проживания
        address_tab = self.create_address_tab()
        tabs.addTab(address_tab, "Адрес и контакты")
        
        # Статус обучения
        status_tab = self.create_status_tab()
        tabs.addTab(status_tab, "Статус обучения")
        
        main_layout.addWidget(tabs)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(20)
        
        self.save_btn = QPushButton("Сохранить изменения")
        self.save_btn.setMinimumWidth(200)
        self.save_btn.setMinimumHeight(50)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff8aa5;
                color: #8b3a4a;
                font-size: 15px;
                font-weight: bold;
                padding: 12px 24px;
                border-radius: 25px;
            }
            QPushButton:hover {
                background-color: #ff7595;
            }
        """)
        self.save_btn.clicked.connect(self.save_data)
        
        self.close_btn = QPushButton("Закрыть")
        self.close_btn.setMinimumWidth(150)
        self.close_btn.setMinimumHeight(50)
        self.close_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffb6c1;
                color: #8b3a4a;
                font-size: 15px;
                padding: 12px 24px;
                border-radius: 25px;
            }
            QPushButton:hover {
                background-color: #ffa0b5;
            }
        """)
        self.close_btn.clicked.connect(self.accept)
        
        # Отключаем редактирование для наблюдателя
        if self.user_role == "Наблюдатель":
            self.save_btn.setEnabled(False)
        
        btn_layout.addStretch()
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.close_btn)
        
        main_layout.addLayout(btn_layout)
        
        main_scroll.setWidget(scroll_content)
        
        dialog_layout = QVBoxLayout(self)
        dialog_layout.addWidget(main_scroll)
        self.setLayout(dialog_layout)
    
    def create_main_tab(self):
        """Вкладка с основной информацией"""
        tab = QWidget()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        
        scroll_content = QWidget()
        layout = QHBoxLayout(scroll_content)
        layout.setSpacing(40)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Левая колонка - фото
        left_col = QVBoxLayout()
        left_col.setAlignment(Qt.AlignTop)
        left_col.setSpacing(20)
        
        self.photo_label = QLabel()
        self.photo_label.setFixedSize(300, 350)
        self.photo_label.setStyleSheet("border: 3px solid #ffb6c1; border-radius: 15px; background-color: white;")
        self.photo_label.setAlignment(Qt.AlignCenter)
        self.photo_label.setText("Нет фото")
        self.photo_label.setFont(QFont("Segoe UI", 12))
        
        left_col.addWidget(self.photo_label)
        
        self.photo_btn = QPushButton("Загрузить фото")
        self.photo_btn.setMinimumHeight(50)
        self.photo_btn.setMinimumWidth(200)
        self.photo_btn.setStyleSheet("font-size: 14px; border-radius: 25px;")
        self.photo_btn.clicked.connect(self.load_photo)
        left_col.addWidget(self.photo_btn)
        
        if self.user_role == "Наблюдатель":
            self.photo_btn.setEnabled(False)
        
        left_col.addStretch()
        layout.addLayout(left_col)
        
        # Правая колонка - форма
        right_col = QFormLayout()
        right_col.setSpacing(20)
        right_col.setLabelAlignment(Qt.AlignRight)
        
        self.last_name = QLineEdit()
        self.last_name.setMinimumWidth(400)
        self.last_name.setMinimumHeight(40)
        self.last_name.setFont(QFont("Segoe UI", 12))
        
        self.first_name = QLineEdit()
        self.first_name.setMinimumWidth(400)
        self.first_name.setMinimumHeight(40)
        self.first_name.setFont(QFont("Segoe UI", 12))
        
        self.middle_name = QLineEdit()
        self.middle_name.setPlaceholderText("Отчество")
        self.middle_name.setMinimumWidth(400)
        self.middle_name.setMinimumHeight(40)
        self.middle_name.setFont(QFont("Segoe UI", 12))
        
        self.age = QSpinBox()
        self.age.setRange(16, 100)
        self.age.setMinimumHeight(40)
        self.age.setFont(QFont("Segoe UI", 12))
        
        self.birth_date = QDateEdit()
        self.birth_date.setCalendarPopup(True)
        self.birth_date.setDisplayFormat("dd.MM.yyyy")
        self.birth_date.setDate(QDate(2000, 1, 1))
        self.birth_date.setMinimumHeight(40)
        self.birth_date.setFont(QFont("Segoe UI", 12))
        
        self.birth_place = QLineEdit()
        self.birth_place.setPlaceholderText("Место рождения")
        self.birth_place.setMinimumHeight(40)
        self.birth_place.setFont(QFont("Segoe UI", 12))
        
        self.nationality = QLineEdit()
        self.nationality.setPlaceholderText("Гражданство")
        self.nationality.setMinimumHeight(40)
        self.nationality.setFont(QFont("Segoe UI", 12))
        
        self.inn = QLineEdit()
        self.inn.setPlaceholderText("ИНН")
        self.inn.setMinimumHeight(40)
        self.inn.setFont(QFont("Segoe UI", 12))
        
        self.snils = QLineEdit()
        self.snils.setPlaceholderText("СНИЛС")
        self.snils.setMinimumHeight(40)
        self.snils.setFont(QFont("Segoe UI", 12))
        
        right_col.addRow(QLabel("Фамилия:"), self.last_name)
        right_col.addRow(QLabel("Имя:"), self.first_name)
        right_col.addRow(QLabel("Отчество:"), self.middle_name)
        right_col.addRow(QLabel("Возраст:"), self.age)
        right_col.addRow(QLabel("Дата рождения:"), self.birth_date)
        right_col.addRow(QLabel("Место рождения:"), self.birth_place)
        right_col.addRow(QLabel("Гражданство:"), self.nationality)
        right_col.addRow(QLabel("ИНН:"), self.inn)
        right_col.addRow(QLabel("СНИЛС:"), self.snils)
        
        if self.user_role == "Наблюдатель":
            for widget in [self.last_name, self.first_name, self.middle_name, self.age,
                          self.birth_date, self.birth_place, self.nationality,
                          self.inn, self.snils]:
                widget.setEnabled(False)
        
        layout.addLayout(right_col)
        
        scroll.setWidget(scroll_content)
        
        tab_layout = QVBoxLayout(tab)
        tab_layout.addWidget(scroll)
        tab.setLayout(tab_layout)
        return tab
    
    def create_documents_tab(self):
        """Вкладка с документами"""
        tab = QWidget()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        
        scroll_content = QWidget()
        layout = QVBoxLayout(scroll_content)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Паспортные данные
        passport_group = QGroupBox("Паспортные данные")
        passport_group.setFont(QFont("Segoe UI", 11, QFont.Bold))
        passport_layout = QFormLayout()
        passport_layout.setSpacing(15)
        
        self.passport_series = QLineEdit()
        self.passport_series.setPlaceholderText("Серия")
        self.passport_series.setMinimumHeight(40)
        self.passport_series.setFont(QFont("Segoe UI", 11))
        
        self.passport_number = QLineEdit()
        self.passport_number.setPlaceholderText("Номер")
        self.passport_number.setMinimumHeight(40)
        self.passport_number.setFont(QFont("Segoe UI", 11))
        
        self.passport_issued = QLineEdit()
        self.passport_issued.setPlaceholderText("Кем выдан")
        self.passport_issued.setMinimumHeight(40)
        self.passport_issued.setFont(QFont("Segoe UI", 11))
        
        self.passport_date = QDateEdit()
        self.passport_date.setCalendarPopup(True)
        self.passport_date.setDisplayFormat("dd.MM.yyyy")
        self.passport_date.setMinimumHeight(40)
        self.passport_date.setFont(QFont("Segoe UI", 11))
        
        self.passport_code = QLineEdit()
        self.passport_code.setPlaceholderText("Код подразделения")
        self.passport_code.setMinimumHeight(40)
        self.passport_code.setFont(QFont("Segoe UI", 11))
        
        passport_layout.addRow(QLabel("Серия:"), self.passport_series)
        passport_layout.addRow(QLabel("Номер:"), self.passport_number)
        passport_layout.addRow(QLabel("Кем выдан:"), self.passport_issued)
        passport_layout.addRow(QLabel("Дата выдачи:"), self.passport_date)
        passport_layout.addRow(QLabel("Код подразделения:"), self.passport_code)
        
        passport_group.setLayout(passport_layout)
        layout.addWidget(passport_group)
        
        # Загруженные документы
        docs_group = QGroupBox("Прикрепленные документы")
        docs_group.setFont(QFont("Segoe UI", 11, QFont.Bold))
        docs_layout = QVBoxLayout()
        
        self.docs_list = QTableWidget()
        self.docs_list.setColumnCount(3)
        self.docs_list.setHorizontalHeaderLabels(["Название", "Дата загрузки", ""])
        self.docs_list.horizontalHeader().setStretchLastSection(False)
        self.docs_list.setColumnWidth(0, 300)
        self.docs_list.setColumnWidth(1, 150)
        self.docs_list.setColumnWidth(2, 100)
        self.docs_list.setMinimumHeight(200)
        self.docs_list.setFont(QFont("Segoe UI", 11))
        self.docs_list.verticalHeader().setDefaultSectionSize(50)
        
        docs_layout.addWidget(self.docs_list)
        
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)
        
        self.add_doc_btn = QPushButton("Добавить документ")
        self.add_doc_btn.setMinimumHeight(45)
        self.add_doc_btn.setMinimumWidth(200)
        self.add_doc_btn.setStyleSheet("font-size: 13px; border-radius: 25px;")
        self.add_doc_btn.clicked.connect(self.add_document)
        
        self.delete_doc_btn = QPushButton("Удалить")
        self.delete_doc_btn.setMinimumHeight(45)
        self.delete_doc_btn.setMinimumWidth(120)
        self.delete_doc_btn.setStyleSheet("font-size: 13px; background-color: #ff8aa5; border-radius: 25px;")
        self.delete_doc_btn.clicked.connect(self.delete_document)
        
        btn_layout.addWidget(self.add_doc_btn)
        btn_layout.addWidget(self.delete_doc_btn)
        btn_layout.addStretch()
        
        docs_layout.addLayout(btn_layout)
        docs_group.setLayout(docs_layout)
        layout.addWidget(docs_group)
        
        if self.user_role == "Наблюдатель":
            self.add_doc_btn.setEnabled(False)
            self.delete_doc_btn.setEnabled(False)
        
        scroll.setWidget(scroll_content)
        
        tab_layout = QVBoxLayout(tab)
        tab_layout.addWidget(scroll)
        tab.setLayout(tab_layout)
        return tab
    
    def create_address_tab(self):
        """Вкладка с адресом и контактами"""
        tab = QWidget()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        
        scroll_content = QWidget()
        layout = QFormLayout(scroll_content)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        self.address = QTextEdit()
        self.address.setMaximumHeight(100)
        self.address.setPlaceholderText("Фактический адрес проживания")
        self.address.setFont(QFont("Segoe UI", 11))
        
        self.registration = QTextEdit()
        self.registration.setMaximumHeight(100)
        self.registration.setPlaceholderText("Адрес регистрации")
        self.registration.setFont(QFont("Segoe UI", 11))
        
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("+7 (___) ___-__-__")
        self.phone.setMinimumHeight(40)
        self.phone.setFont(QFont("Segoe UI", 11))
        
        self.email = QLineEdit()
        self.email.setPlaceholderText("email@example.com")
        self.email.setMinimumHeight(40)
        self.email.setFont(QFont("Segoe UI", 11))
        
        self.parent_phone = QLineEdit()
        self.parent_phone.setPlaceholderText("Телефон родителей")
        self.parent_phone.setMinimumHeight(40)
        self.parent_phone.setFont(QFont("Segoe UI", 11))
        
        self.parent_info = QTextEdit()
        self.parent_info.setMaximumHeight(80)
        self.parent_info.setPlaceholderText("ФИО родителей, место работы")
        self.parent_info.setFont(QFont("Segoe UI", 11))
        
        layout.addRow(QLabel("Адрес проживания:"), self.address)
        layout.addRow(QLabel("Адрес регистрации:"), self.registration)
        layout.addRow(QLabel("Телефон:"), self.phone)
        layout.addRow(QLabel("Email:"), self.email)
        layout.addRow(QLabel("Телефон родителей:"), self.parent_phone)
        layout.addRow(QLabel("Информация о родителях:"), self.parent_info)
        
        if self.user_role == "Наблюдатель":
            for widget in [self.address, self.registration, self.phone, 
                          self.email, self.parent_phone, self.parent_info]:
                widget.setEnabled(False)
        
        scroll.setWidget(scroll_content)
        
        tab_layout = QVBoxLayout(tab)
        tab_layout.addWidget(scroll)
        tab.setLayout(tab_layout)
        return tab
    
    def create_status_tab(self):
        """Вкладка со статусом обучения"""
        tab = QWidget()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        
        scroll_content = QWidget()
        layout = QFormLayout(scroll_content)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        self.status_combo = QComboBox()
        for status_id, status_name in STUDENT_STATUS:
            self.status_combo.addItem(status_name, status_id)
        self.status_combo.setMinimumHeight(40)
        self.status_combo.setFont(QFont("Segoe UI", 11))
        
        self.course = QSpinBox()
        self.course.setRange(1, 6)
        self.course.setValue(2)
        self.course.setMinimumHeight(40)
        self.course.setFont(QFont("Segoe UI", 11))
        
        self.group = QLineEdit()
        if self.student_data and len(self.student_data) > 5:
            self.group.setText(self.student_data[5] or "")
        self.group.setMinimumHeight(40)
        self.group.setFont(QFont("Segoe UI", 11))
        
        self.faculty = QLineEdit()
        self.faculty.setPlaceholderText("Факультет")
        self.faculty.setText("Информационных технологий")
        self.faculty.setMinimumHeight(40)
        self.faculty.setFont(QFont("Segoe UI", 11))
        
        self.specialty = QLineEdit()
        self.specialty.setPlaceholderText("Специальность")
        self.specialty.setText("Программная инженерия")
        self.specialty.setMinimumHeight(40)
        self.specialty.setFont(QFont("Segoe UI", 11))
        
        self.edu_form = QComboBox()
        self.edu_form.addItems(["Очная", "Заочная", "Очно-заочная"])
        self.edu_form.setMinimumHeight(40)
        self.edu_form.setFont(QFont("Segoe UI", 11))
        
        self.edu_base = QComboBox()
        self.edu_base.addItems(["Бюджет", "Контракт"])
        self.edu_base.setMinimumHeight(40)
        self.edu_base.setFont(QFont("Segoe UI", 11))
        
        self.enroll_date = QDateEdit()
        self.enroll_date.setCalendarPopup(True)
        self.enroll_date.setDisplayFormat("dd.MM.yyyy")
        self.enroll_date.setDate(QDate(2021, 9, 1))
        self.enroll_date.setMinimumHeight(40)
        self.enroll_date.setFont(QFont("Segoe UI", 11))
        
        self.grad_date = QDateEdit()
        self.grad_date.setCalendarPopup(True)
        self.grad_date.setDisplayFormat("dd.MM.yyyy")
        self.grad_date.setDate(QDate(2025, 6, 30))
        self.grad_date.setMinimumHeight(40)
        self.grad_date.setFont(QFont("Segoe UI", 11))
        
        layout.addRow(QLabel("Статус:"), self.status_combo)
        layout.addRow(QLabel("Курс:"), self.course)
        layout.addRow(QLabel("Группа:"), self.group)
        layout.addRow(QLabel("Факультет:"), self.faculty)
        layout.addRow(QLabel("Специальность:"), self.specialty)
        layout.addRow(QLabel("Форма обучения:"), self.edu_form)
        layout.addRow(QLabel("Основа обучения:"), self.edu_base)
        layout.addRow(QLabel("Дата поступления:"), self.enroll_date)
        layout.addRow(QLabel("Дата окончания:"), self.grad_date)
        
        if self.user_role == "Наблюдатель":
            for widget in [self.status_combo, self.course, self.group, self.faculty,
                          self.specialty, self.edu_form, self.edu_base,
                          self.enroll_date, self.grad_date]:
                widget.setEnabled(False)
        
        scroll.setWidget(scroll_content)
        
        tab_layout = QVBoxLayout(tab)
        tab_layout.addWidget(scroll)
        tab.setLayout(tab_layout)
        return tab
    
    def load_photo(self):
        """Загрузка фото студента"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Выберите фото", "", "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        
        if file_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ext = os.path.splitext(file_path)[1]
            filename = f"student_{timestamp}{ext}"
            new_path = os.path.join("student_photos", filename)
            
            shutil.copy2(file_path, new_path)
            self.photo_path = new_path
            
            pixmap = QPixmap(new_path)
            if not pixmap.isNull():
                pixmap = pixmap.scaled(300, 350, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.photo_label.setPixmap(pixmap)
                self.photo_label.setText("")
    
    def add_document(self):
        """Добавление документа"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Выберите документ", "", "All Files (*.*)"
        )
        
        if file_path:
            filename = os.path.basename(file_path)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name, ext = os.path.splitext(filename)
            new_filename = f"{name}_{timestamp}{ext}"
            new_path = os.path.join("student_documents", new_filename)
            
            shutil.copy2(file_path, new_path)
            
            if self.student_id:
                doc_id = self.db.add_document(self.student_id, filename, new_path)
                self.documents_ids.append(doc_id)
            
            row = self.docs_list.rowCount()
            self.docs_list.insertRow(row)
            
            self.docs_list.setItem(row, 0, QTableWidgetItem(filename))
            self.docs_list.setItem(row, 1, QTableWidgetItem(datetime.now().strftime("%d.%m.%Y %H:%M")))
            
            view_btn = QPushButton("Открыть")
            view_btn.setMaximumWidth(80)
            view_btn.clicked.connect(lambda checked, r=row: self.view_document_at_row(r))
            self.docs_list.setCellWidget(row, 2, view_btn)
            
            self.documents_paths.append(new_path)
    
    def view_document_at_row(self, row):
        """Просмотр документа по индексу"""
        if 0 <= row < len(self.documents_paths):
            path = self.documents_paths[row]
            if os.path.exists(path):
                os.startfile(path)
    
    def delete_document(self):
        """Удаление документа"""
        row = self.docs_list.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите документ!")
            return
        
        reply = QMessageBox.question(self, "Подтверждение", "Удалить документ?", QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            if row < len(self.documents_paths):
                path = self.documents_paths[row]
                if os.path.exists(path):
                    os.remove(path)
                
                if row < len(self.documents_ids) and self.documents_ids[row]:
                    self.db.delete_document(self.documents_ids[row])
                
                del self.documents_paths[row]
                if row < len(self.documents_ids):
                    del self.documents_ids[row]
            
            self.docs_list.removeRow(row)
    
    def save_data(self):
        """Сохранение данных"""
        if not self.student_id:
            return
        
        # Сохраняем основные данные
        student_data = {
            'last_name': self.last_name.text(),
            'first_name': self.first_name.text(),
            'middle_name': self.middle_name.text(),
            'age': self.age.value(),
            'group': self.group.text(),
            'photo_path': self.photo_path,
            'birth_date': self.birth_date.date().toString("yyyy-MM-dd"),
            'birth_place': self.birth_place.text(),
            'nationality': self.nationality.text(),
            'inn': self.inn.text(),
            'snils': self.snils.text(),
            'phone': self.phone.text(),
            'email': self.email.text(),
            'address': self.address.toPlainText(),
            'registration': self.registration.toPlainText(),
            'parent_phone': self.parent_phone.text(),
            'parent_info': self.parent_info.toPlainText(),
            'status': self.status_combo.currentData(),
            'course': self.course.value(),
            'faculty': self.faculty.text(),
            'specialty': self.specialty.text(),
            'edu_form': self.edu_form.currentText(),
            'edu_base': self.edu_base.currentText(),
            'enroll_date': self.enroll_date.date().toString("yyyy-MM-dd"),
            'grad_date': self.grad_date.date().toString("yyyy-MM-dd")
        }
        
        self.db.update_student(self.student_id, student_data)
        
        # Сохраняем паспорт
        passport_data = {
            'series': self.passport_series.text(),
            'number': self.passport_number.text(),
            'issued_by': self.passport_issued.text(),
            'issue_date': self.passport_date.date().toString("yyyy-MM-dd"),
            'department_code': self.passport_code.text()
        }
        self.db.save_passport(self.student_id, passport_data)
        
        QMessageBox.information(self, "Успех", "Данные сохранены!")
        self.accept()