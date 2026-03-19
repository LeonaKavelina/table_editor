import sqlite3
import os
from datetime import datetime

class Database:
    def __init__(self, db_name="students.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
        self.add_test_data()
    
    def connect(self):
        """Подключение к БД"""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
    
    def create_tables(self):
        """Создание всех таблиц"""
        
        # Таблица студентов
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_name TEXT NOT NULL,
                first_name TEXT NOT NULL,
                middle_name TEXT,
                age INTEGER,
                group_name TEXT,
                photo_path TEXT,
                birth_date TEXT,
                birth_place TEXT,
                nationality TEXT,
                inn TEXT,
                snils TEXT,
                phone TEXT,
                email TEXT,
                address TEXT,
                registration TEXT,
                parent_phone TEXT,
                parent_info TEXT,
                status TEXT DEFAULT 'active',
                course INTEGER DEFAULT 1,
                faculty TEXT,
                specialty TEXT,
                edu_form TEXT,
                edu_base TEXT,
                enroll_date TEXT,
                grad_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Таблица паспортных данных
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS passports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER UNIQUE,
                series TEXT,
                number TEXT,
                issued_by TEXT,
                issue_date TEXT,
                department_code TEXT,
                FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
            )
        ''')
        
        # Таблица документов
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                filename TEXT,
                file_path TEXT,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
            )
        ''')
        
        self.conn.commit()
    
    def add_test_data(self):
        """Добавление тестовых данных"""
        self.cursor.execute("SELECT COUNT(*) FROM students")
        if self.cursor.fetchone()[0] == 0:
            test_students = [
                ('Федоренко', 'Полина', '', 18, '9ПР-1.23', '', '2005-05-15', 'Ярцево', 'РФ', '', '', '+7(900)123-45-67', 'polina@mail.ru', 'ул. Ленина 10', 'ул. Ленина 10', '', ''),
                ('Малышева', 'Александра', '', 30, '9ПР-1.23', '', '1993-03-20', 'СПб', 'РФ', '', '', '+7(900)234-56-78', 'sasha@mail.ru', 'ул. Пушкина 5', 'ул. Пушкина 5', '', ''),
                ('Сидорова', 'Анна', '', 20, '9ПР-2.23', '', '2003-08-10', 'Казань', 'РФ', '', '', '+7(900)345-67-89', 'anna@mail.ru', 'ул. Гагарина 15', 'ул. Гагарина 15', '', ''),
            ]
            
            for student in test_students:
                self.cursor.execute('''
                    INSERT INTO students (
                        last_name, first_name, middle_name, age, group_name, photo_path,
                        birth_date, birth_place, nationality, inn, snils, phone, email,
                        address, registration, parent_phone, parent_info
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', student)
            
            self.conn.commit()
    
    def get_all_students(self):
        """Получить всех студентов"""
        self.cursor.execute("SELECT id, last_name, first_name, middle_name, age, group_name FROM students ORDER BY last_name")
        return self.cursor.fetchall()
    
    def get_students_by_group(self, group_name):
        """Получить студентов по группе"""
        self.cursor.execute("SELECT id, last_name, first_name, middle_name, age, group_name FROM students WHERE group_name = ? ORDER BY last_name", (group_name,))
        return self.cursor.fetchall()
    
    def get_student_by_id(self, student_id):
        """Получить студента по ID"""
        self.cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        return self.cursor.fetchone()
    
    def get_passport(self, student_id):
        """Получить паспорт студента"""
        self.cursor.execute("SELECT * FROM passports WHERE student_id = ?", (student_id,))
        return self.cursor.fetchone()
    
    def get_documents(self, student_id):
        """Получить документы студента"""
        self.cursor.execute("SELECT id, filename, file_path, upload_date FROM documents WHERE student_id = ? ORDER BY upload_date DESC", (student_id,))
        return self.cursor.fetchall()
    
    def add_student(self, data):
        """Добавить студента"""
        query = '''
            INSERT INTO students (
                last_name, first_name, middle_name, age, group_name, photo_path,
                birth_date, birth_place, nationality, inn, snils, phone, email,
                address, registration, parent_phone, parent_info,
                status, course, faculty, specialty, edu_form, edu_base,
                enroll_date, grad_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''
        params = (
            data.get('last_name', ''), data.get('first_name', ''), data.get('middle_name', ''),
            data.get('age', 0), data.get('group', ''), data.get('photo_path', ''),
            data.get('birth_date', ''), data.get('birth_place', ''), data.get('nationality', ''),
            data.get('inn', ''), data.get('snils', ''), data.get('phone', ''),
            data.get('email', ''), data.get('address', ''), data.get('registration', ''),
            data.get('parent_phone', ''), data.get('parent_info', ''),
            data.get('status', 'active'), data.get('course', 1),
            data.get('faculty', ''), data.get('specialty', ''),
            data.get('edu_form', ''), data.get('edu_base', ''),
            data.get('enroll_date', ''), data.get('grad_date', '')
        )
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor.lastrowid
    
    def update_student(self, student_id, data):
        """Обновить данные студента"""
        query = '''
            UPDATE students SET
                last_name=?, first_name=?, middle_name=?, age=?, group_name=?,
                photo_path=?, birth_date=?, birth_place=?, nationality=?,
                inn=?, snils=?, phone=?, email=?, address=?, registration=?,
                parent_phone=?, parent_info=?, status=?, course=?, faculty=?,
                specialty=?, edu_form=?, edu_base=?, enroll_date=?, grad_date=?
            WHERE id=?
        '''
        params = (
            data.get('last_name', ''), data.get('first_name', ''), data.get('middle_name', ''),
            data.get('age', 0), data.get('group', ''), data.get('photo_path', ''),
            data.get('birth_date', ''), data.get('birth_place', ''), data.get('nationality', ''),
            data.get('inn', ''), data.get('snils', ''), data.get('phone', ''),
            data.get('email', ''), data.get('address', ''), data.get('registration', ''),
            data.get('parent_phone', ''), data.get('parent_info', ''),
            data.get('status', 'active'), data.get('course', 1),
            data.get('faculty', ''), data.get('specialty', ''),
            data.get('edu_form', ''), data.get('edu_base', ''),
            data.get('enroll_date', ''), data.get('grad_date', ''),
            student_id
        )
        self.cursor.execute(query, params)
        self.conn.commit()
    
    def delete_student(self, student_id):
        """Удалить студента"""
        self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()
    
    def save_passport(self, student_id, passport_data):
        """Сохранить паспортные данные"""
        # Проверяем, есть ли уже паспорт
        self.cursor.execute("SELECT id FROM passports WHERE student_id = ?", (student_id,))
        existing = self.cursor.fetchone()
        
        if existing:
            # Обновляем существующий
            self.cursor.execute('''
                UPDATE passports SET
                    series=?, number=?, issued_by=?, issue_date=?, department_code=?
                WHERE student_id=?
            ''', (
                passport_data.get('series', ''), passport_data.get('number', ''),
                passport_data.get('issued_by', ''), passport_data.get('issue_date', ''),
                passport_data.get('department_code', ''), student_id
            ))
        else:
            # Создаем новый
            self.cursor.execute('''
                INSERT INTO passports (student_id, series, number, issued_by, issue_date, department_code)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                student_id,
                passport_data.get('series', ''), passport_data.get('number', ''),
                passport_data.get('issued_by', ''), passport_data.get('issue_date', ''),
                passport_data.get('department_code', '')
            ))
        self.conn.commit()
    
    def add_document(self, student_id, filename, file_path):
        """Добавить документ"""
        self.cursor.execute('''
            INSERT INTO documents (student_id, filename, file_path)
            VALUES (?, ?, ?)
        ''', (student_id, filename, file_path))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def delete_document(self, doc_id):
        """Удалить документ"""
        self.cursor.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
        self.conn.commit()
    
    def close(self):
        """Закрыть соединение"""
        if self.conn:
            self.conn.close()