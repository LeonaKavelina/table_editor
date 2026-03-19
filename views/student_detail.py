from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QLineEdit, QTextEdit, QComboBox,
                             QTableWidget, QTableWidgetItem, QMessageBox,
                             QFileDialog, QGroupBox, QFormLayout, QSpinBox,
                             QTabWidget, QWidget, QDateEdit)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QPixmap, QFont
from models.constants import STUDENT_STATUS, ACHIEVEMENT_TYPES
import os
import shutil

class StudentDetailDialog(QDialog):
    def __init__(self, db, student_id=None, parent=None):
        super().__init__(parent)
        self.db = db
        self.student_id = student_id
        self.student_data = None
        self.photo_path = None
        
        self.setWindowTitle("Личное дело студента")
        self.setMinimumSize(1000, 700)
        
        # Создаем папку для фото если нет
        if not os.path.exists("student_photos"):
            os.makedirs("student_photos")
        
        # Загружаем данные если редактируем
        if student_id:
            self.load_student_data()
        
        self.init_ui()
    
    def load_student_data(self):
        """Загрузка данных студента"""
        from models.student import Student
        student_model = Student(self.db)
        self.student_data = student_model.get_by_id(self.student_id)
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Вкладки
        tabs = QTabWidget()
        
        # Вкладка основной информации
        main_tab = self.create_main_tab()
        tabs.addTab(main_tab, "Основная информация")
        
        # Вкладка успеваемости
        grades_tab = self.create_grades_tab()
        tabs.addTab(grades_tab, "Успеваемость")
        
        # Вкладка достижений
        achievements_tab = self.create_achievements_tab()
        tabs.addTab(achievements_tab, "Достижения")
        
        layout.addWidget(tabs)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Сохранить")
        self.save_btn.clicked.connect(self.save_student)
        self.save_btn.setMinimumWidth(120)
        self.save_btn.setMinimumHeight(40)
        
        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.clicked.connect(self.reject)
        self.cancel_btn.setMinimumWidth(120)
        self.cancel_btn.setMinimumHeight(40)
        
        btn_layout.addStretch()
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def create_main_tab(self):
        """Создание вкладки с основной информацией"""
        tab = QWidget()
        layout = QHBoxLayout()
        layout.setSpacing(30)
        
        # Левая колонка - фото
        left_col = QVBoxLayout()
        left_col.setAlignment(Qt.AlignTop)
        
        self.photo_label = QLabel()
        self.photo_label.setFixedSize(250, 300)
        self.photo_label.setStyleSheet("border: 2px solid #ffb6c1; border-radius: 10px; background-color: white;")
        self.photo_label.setAlignment(Qt.AlignCenter)
        self.photo_label.setText("Нет фото")
        
        # Если есть фото, загружаем
        if self.student_data and self.student_data[7]:  # photo_path
            pixmap = QPixmap(self.student_data[7])
            if not pixmap.isNull():
                pixmap = pixmap.scaled(250, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.photo_label.setPixmap(pixmap)
                self.photo_label.setText("")
        
        left_col.addWidget(self.photo_label)
        
        self.photo_btn = QPushButton("Загрузить фото")
        self.photo_btn.setMinimumHeight(40)
        self.photo_btn.clicked.connect(self.load_photo)
        left_col.addWidget(self.photo_btn)
        
        # Информация о группе и факультете
        if self.student_data:
            info_group = QGroupBox("Информация")
            info_layout = QFormLayout()
            
            info_layout.addRow("Факультет:", QLabel(self.student_data[13] or ""))
            info_layout.addRow("Кафедра:", QLabel(self.student_data[12] or ""))
            info_layout.addRow("Группа:", QLabel(self.student_data[11] or ""))
            info_layout.addRow("Курс:", QLabel(str(self.student_data[14] or "")))
            
            info_group.setLayout(info_layout)
            left_col.addWidget(info_group)
        
        left_col.addStretch()
        layout.addLayout(left_col)
        
        # Правая колонка - форма
        right_col = QFormLayout()
        right_col.setSpacing(15)
        right_col.setLabelAlignment(Qt.AlignRight)
        
        # Поля ввода
        self.last_name = QLineEdit()
        self.last_name.setMinimumWidth(350)
        self.last_name.setMinimumHeight(35)
        if self.student_data:
            self.last_name.setText(self.student_data[1])
        
        self.first_name = QLineEdit()
        self.first_name.setMinimumHeight(35)
        if self.student_data:
            self.first_name.setText(self.student_data[2])
        
        self.middle_name = QLineEdit()
        self.middle_name.setMinimumHeight(35)
        if self.student_data and self.student_data[3]:
            self.middle_name.setText(self.student_data[3])
        
        # Дата рождения
        self.birth_date = QDateEdit()
        self.birth_date.setCalendarPopup(True)
        self.birth_date.setDisplayFormat("dd.MM.yyyy")
        self.birth_date.setMinimumHeight(35)
        if self.student_data and self.student_data[4]:
            date_parts = self.student_data[4].split('-')
            if len(date_parts) == 3:
                self.birth_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
        
        self.email = QLineEdit()
        self.email.setMinimumHeight(35)
        if self.student_data:
            self.email.setText(self.student_data[5])
        
        self.phone = QLineEdit()
        self.phone.setMinimumHeight(35)
        if self.student_data:
            self.phone.setText(self.student_data[6])
        
        # Номер студенческого
        self.student_id_field = QLineEdit()
        self.student_id_field.setMinimumHeight(35)
        if self.student_data:
            self.student_id_field.setText(self.student_data[9] or "")
        
        # Группа
        self.group_combo = QComboBox()
        self.group_combo.setMinimumHeight(35)
        groups = self.db.fetch_all("SELECT id, name FROM groups ORDER BY name")
        for group_id, name in groups:
            self.group_combo.addItem(name, group_id)
        if self.student_data and self.student_data[8]:
            index = self.group_combo.findData(self.student_data[8])
            if index >= 0:
                self.group_combo.setCurrentIndex(index)
        
        # Дата поступления
        self.enrollment_date = QDateEdit()
        self.enrollment_date.setCalendarPopup(True)
        self.enrollment_date.setDisplayFormat("dd.MM.yyyy")
        self.enrollment_date.setDate(QDate.currentDate())
        self.enrollment_date.setMinimumHeight(35)
        if self.student_data and self.student_data[10]:
            date_parts = self.student_data[10].split('-')
            if len(date_parts) == 3:
                self.enrollment_date.setDate(QDate(int(date_parts[0]), int(date_parts[1]), int(date_parts[2])))
        
        # Статус
        self.status_combo = QComboBox()
        self.status_combo.setMinimumHeight(35)
        for status_id, status_name in STUDENT_STATUS:
            self.status_combo.addItem(status_name, status_id)
        if self.student_data:
            index = self.status_combo.findData(self.student_data[11])
            if index >= 0:
                self.status_combo.setCurrentIndex(index)
        
        # Добавляем поля в форму
        right_col.addRow("Фамилия:", self.last_name)
        right_col.addRow("Имя:", self.first_name)
        right_col.addRow("Отчество:", self.middle_name)
        right_col.addRow("Дата рождения:", self.birth_date)
        right_col.addRow("Email:", self.email)
        right_col.addRow("Телефон:", self.phone)
        right_col.addRow("Студенческий билет:", self.student_id_field)
        right_col.addRow("Группа:", self.group_combo)
        right_col.addRow("Дата поступления:", self.enrollment_date)
        right_col.addRow("Статус:", self.status_combo)
        
        layout.addLayout(right_col)
        
        tab.setLayout(layout)
        return tab
    
    def create_grades_tab(self):
        """Создание вкладки с оценками"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Таблица оценок
        self.grades_table = QTableWidget()
        self.grades_table.setColumnCount(5)
        self.grades_table.setHorizontalHeaderLabels(["Предмет", "Оценка", "Семестр", "Год", "Преподаватель"])
        
        if self.student_id:
            from models.student import Student
            student_model = Student(self.db)
            grades = student_model.get_grades(self.student_id)
            
            self.grades_table.setRowCount(len(grades))
            for row, grade in enumerate(grades):
                self.grades_table.setItem(row, 0, QTableWidgetItem(grade[8] or ""))  # subject_name
                self.grades_table.setItem(row, 1, QTableWidgetItem(str(grade[3])))
                self.grades_table.setItem(row, 2, QTableWidgetItem(str(grade[4])))
                self.grades_table.setItem(row, 3, QTableWidgetItem(str(grade[5])))
                self.grades_table.setItem(row, 4, QTableWidgetItem(grade[7] or ""))
        
        layout.addWidget(self.grades_table)
        
        # Кнопки управления
        btn_layout = QHBoxLayout()
        
        self.add_grade_btn = QPushButton("Добавить оценку")
        self.add_grade_btn.setMinimumHeight(40)
        self.add_grade_btn.clicked.connect(self.add_grade)
        
        btn_layout.addWidget(self.add_grade_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        tab.setLayout(layout)
        return tab
    
    def create_achievements_tab(self):
        """Создание вкладки с достижениями"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Таблица достижений
        self.achievements_table = QTableWidget()
        self.achievements_table.setColumnCount(4)
        self.achievements_table.setHorizontalHeaderLabels(["Название", "Тип", "Дата", "Описание"])
        
        if self.student_id:
            from models.student import Student
            student_model = Student(self.db)
            achievements = student_model.get_achievements(self.student_id)
            
            self.achievements_table.setRowCount(len(achievements))
            for row, ach in enumerate(achievements):
                self.achievements_table.setItem(row, 0, QTableWidgetItem(ach[2]))
                
                type_text = dict(ACHIEVEMENT_TYPES).get(ach[4], ach[4])
                self.achievements_table.setItem(row, 1, QTableWidgetItem(type_text))
                
                self.achievements_table.setItem(row, 2, QTableWidgetItem(ach[5] or ""))
                self.achievements_table.setItem(row, 3, QTableWidgetItem(ach[3] or ""))
        
        layout.addWidget(self.achievements_table)
        
        # Кнопки управления
        btn_layout = QHBoxLayout()
        
        self.add_achievement_btn = QPushButton("Добавить достижение")
        self.add_achievement_btn.setMinimumHeight(40)
        self.add_achievement_btn.clicked.connect(self.add_achievement)
        
        btn_layout.addWidget(self.add_achievement_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        tab.setLayout(layout)
        return tab
    
    def load_photo(self):
        """Загрузка фото"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Выберите фото", "", "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        
        if file_path:
            # Копируем фото в папку проекта
            filename = os.path.basename(file_path)
            new_path = os.path.join("student_photos", filename)
            
            # Если файл уже существует, добавляем число
            counter = 1
            while os.path.exists(new_path):
                name, ext = os.path.splitext(filename)
                new_path = os.path.join("student_photos", f"{name}_{counter}{ext}")
                counter += 1
            
            shutil.copy2(file_path, new_path)
            self.photo_path = new_path
            
            # Отображаем фото
            pixmap = QPixmap(new_path)
            if not pixmap.isNull():
                pixmap = pixmap.scaled(250, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.photo_label.setPixmap(pixmap)
                self.photo_label.setText("")
    
    def add_grade(self):
        """Добавление оценки"""
        if not self.student_id:
            QMessageBox.warning(self, "Ошибка", "Сначала сохраните основную информацию")
            return
        
        from PyQt5.QtWidgets import QDialog, QVBoxLayout, QFormLayout, QSpinBox, QComboBox, QLineEdit
        
        dialog = QDialog(self)
        dialog.setWindowTitle("Добавить оценку")
        dialog.setMinimumWidth(400)
        
        layout = QVBoxLayout()
        form = QFormLayout()
        
        # Предметы
        subject_combo = QComboBox()
        subjects = self.db.fetch_all("SELECT id, name FROM subjects ORDER BY name")
        for sub_id, name in subjects:
            subject_combo.addItem(name, sub_id)
        
        # Оценка
        grade_spin = QSpinBox()
        grade_spin.setRange(2, 5)
        
        # Семестр
        semester_spin = QSpinBox()
        semester_spin.setRange(1, 10)
        
        # Год
        year_spin = QSpinBox()
        year_spin.setRange(2000, 2030)
        year_spin.setValue(2024)
        
        # Преподаватель
        teacher_edit = QLineEdit()
        
        form.addRow("Предмет:", subject_combo)
        form.addRow("Оценка:", grade_spin)
        form.addRow("Семестр:", semester_spin)
        form.addRow("Год:", year_spin)
        form.addRow("Преподаватель:", teacher_edit)
        
        layout.addLayout(form)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")
        
        ok_btn.clicked.connect(dialog.accept)
        cancel_btn.clicked.connect(dialog.reject)
        
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            from models.student import Student
            student_model = Student(self.db)
            student_model.add_grade(
                self.student_id,
                subject_combo.currentData(),
                grade_spin.value(),
                semester_spin.value(),
                year_spin.value(),
                teacher_edit.text()
            )
            QMessageBox.information(self, "Успех", "Оценка добавлена")
            # Обновляем таблицу оценок
            self.refresh_grades()
    
    def add_achievement(self):
        """Добавление достижения"""
        if not self.student_id:
            QMessageBox.warning(self, "Ошибка", "Сначала сохраните основную информацию")
            return
        
        from PyQt5.QtWidgets import QDialog, QVBoxLayout, QFormLayout, QComboBox, QTextEdit, QLineEdit, QFileDialog
        
        dialog = QDialog(self)
        dialog.setWindowTitle("Добавить достижение")
        dialog.setMinimumWidth(500)
        
        layout = QVBoxLayout()
        form = QFormLayout()
        
        # Название
        title_edit = QLineEdit()
        
        # Тип
        type_combo = QComboBox()
        for type_id, type_name in ACHIEVEMENT_TYPES:
            type_combo.addItem(type_name, type_id)
        
        # Описание
        desc_edit = QTextEdit()
        desc_edit.setMaximumHeight(100)
        
        # Файл
        file_path_edit = QLineEdit()
        file_path_edit.setReadOnly(True)
        file_btn = QPushButton("Выбрать файл")
        
        file_layout = QHBoxLayout()
        file_layout.addWidget(file_path_edit)
        file_layout.addWidget(file_btn)
        
        form.addRow("Название:", title_edit)
        form.addRow("Тип:", type_combo)
        form.addRow("Описание:", desc_edit)
        form.addRow("Файл:", file_layout)
        
        layout.addLayout(form)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        cancel_btn = QPushButton("Отмена")
        
        ok_btn.clicked.connect(dialog.accept)
        cancel_btn.clicked.connect(dialog.reject)
        
        btn_layout.addWidget(ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)
        
        dialog.setLayout(layout)
        
        def choose_file():
            file_path, _ = QFileDialog.getOpenFileName(
                dialog, "Выберите файл", "", "All Files (*.*)"
            )
            if file_path:
                file_path_edit.setText(file_path)
        
        file_btn.clicked.connect(choose_file)
        
        if dialog.exec_() == QDialog.Accepted:
            from models.student import Student
            
            # Копируем файл если выбран
            file_path = ""
            if file_path_edit.text():
                src_path = file_path_edit.text()
                filename = os.path.basename(src_path)
                dest_path = os.path.join("student_photos", filename)
                
                # Копируем с уникальным именем
                counter = 1
                while os.path.exists(dest_path):
                    name, ext = os.path.splitext(filename)
                    dest_path = os.path.join("student_photos", f"{name}_{counter}{ext}")
                    counter += 1
                
                shutil.copy2(src_path, dest_path)
                file_path = dest_path
            
            student_model = Student(self.db)
            student_model.add_achievement(
                self.student_id,
                title_edit.text(),
                desc_edit.toPlainText(),
                type_combo.currentData(),
                file_path
            )
            QMessageBox.information(self, "Успех", "Достижение добавлено")
            self.refresh_achievements()
    
    def refresh_grades(self):
        """Обновить таблицу оценок"""
        from models.student import Student
        student_model = Student(self.db)
        grades = student_model.get_grades(self.student_id)
        
        self.grades_table.setRowCount(len(grades))
        for row, grade in enumerate(grades):
            self.grades_table.setItem(row, 0, QTableWidgetItem(grade[8] or ""))
            self.grades_table.setItem(row, 1, QTableWidgetItem(str(grade[3])))
            self.grades_table.setItem(row, 2, QTableWidgetItem(str(grade[4])))
            self.grades_table.setItem(row, 3, QTableWidgetItem(str(grade[5])))
            self.grades_table.setItem(row, 4, QTableWidgetItem(grade[7] or ""))
    
    def refresh_achievements(self):
        """Обновить таблицу достижений"""
        from models.student import Student
        student_model = Student(self.db)
        achievements = student_model.get_achievements(self.student_id)
        
        self.achievements_table.setRowCount(len(achievements))
        for row, ach in enumerate(achievements):
            self.achievements_table.setItem(row, 0, QTableWidgetItem(ach[2]))
            type_text = dict(ACHIEVEMENT_TYPES).get(ach[4], ach[4])
            self.achievements_table.setItem(row, 1, QTableWidgetItem(type_text))
            self.achievements_table.setItem(row, 2, QTableWidgetItem(ach[5] or ""))
            self.achievements_table.setItem(row, 3, QTableWidgetItem(ach[3] or ""))
    
    def save_student(self):
        """Сохранение студента"""
        data = {
            'last_name': self.last_name.text(),
            'first_name': self.first_name.text(),
            'middle_name': self.middle_name.text(),
            'birth_date': self.birth_date.date().toString("yyyy-MM-dd"),
            'email': self.email.text(),
            'phone': self.phone.text(),
            'photo_path': self.photo_path or (self.student_data[7] if self.student_data else ''),
            'group_id': self.group_combo.currentData(),
            'student_id': self.student_id_field.text(),
            'enrollment_date': self.enrollment_date.date().toString("yyyy-MM-dd"),
            'status': self.status_combo.currentData()
        }
        
        from models.student import Student
        student_model = Student(self.db)
        
        if self.student_id:
            # Обновление
            student_model.update(self.student_id, data)
            QMessageBox.information(self, "Успех", "Данные студента обновлены")
        else:
            # Добавление нового
            new_id = student_model.add(data)
            self.student_id = new_id
            QMessageBox.information(self, "Успех", "Студент добавлен")
        
        self.accept()