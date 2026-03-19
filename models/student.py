from database import Database
import os
from datetime import datetime

class Student:
    def __init__(self, db):
        self.db = db
    
    def get_all(self):
        """Получить всех студентов"""
        query = '''
            SELECT s.*, g.name as group_name, d.name as department_name, f.name as faculty_name
            FROM students s
            LEFT JOIN groups g ON s.group_id = g.id
            LEFT JOIN departments d ON g.department_id = d.id
            LEFT JOIN faculties f ON d.faculty_id = f.id
            ORDER BY s.last_name, s.first_name
        '''
        return self.db.fetch_all(query)
    
    def get_by_id(self, student_id):
        """Получить студента по ID"""
        query = '''
            SELECT s.*, g.name as group_name, d.name as department_name, f.name as faculty_name,
                   g.course, g.year
            FROM students s
            LEFT JOIN groups g ON s.group_id = g.id
            LEFT JOIN departments d ON g.department_id = d.id
            LEFT JOIN faculties f ON d.faculty_id = f.id
            WHERE s.id = ?
        '''
        return self.db.fetch_one(query, (student_id,))
    
    def get_grades(self, student_id):
        """Получить оценки студента"""
        query = '''
            SELECT g.*, sub.name as subject_name
            FROM grades g
            JOIN subjects sub ON g.subject_id = sub.id
            WHERE g.student_id = ?
            ORDER BY g.year DESC, g.semester
        '''
        return self.db.fetch_all(query, (student_id,))
    
    def get_achievements(self, student_id):
        """Получить достижения студента"""
        query = '''
            SELECT * FROM achievements
            WHERE student_id = ?
            ORDER BY date DESC
        '''
        return self.db.fetch_all(query, (student_id,))
    
    def add(self, data):
        """Добавить студента"""
        query = '''
            INSERT INTO students (
                last_name, first_name, middle_name, birth_date,
                email, phone, photo_path, group_id, student_id,
                enrollment_date, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''
        params = (
            data['last_name'], data['first_name'], data.get('middle_name', ''),
            data.get('birth_date', ''), data['email'], data['phone'],
            data.get('photo_path', ''), data['group_id'],
            data.get('student_id', ''), data.get('enrollment_date', ''),
            data.get('status', 'active')
        )
        self.db.execute_query(query, params)
        return self.db.cursor.lastrowid
    
    def update(self, student_id, data):
        """Обновить студента"""
        query = '''
            UPDATE students SET
                last_name = ?, first_name = ?, middle_name = ?,
                birth_date = ?, email = ?, phone = ?, photo_path = ?,
                group_id = ?, student_id = ?, enrollment_date = ?,
                status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        '''
        params = (
            data['last_name'], data['first_name'], data.get('middle_name', ''),
            data.get('birth_date', ''), data['email'], data['phone'],
            data.get('photo_path', ''), data['group_id'],
            data.get('student_id', ''), data.get('enrollment_date', ''),
            data.get('status', 'active'), student_id
        )
        self.db.execute_query(query, params)
    
    def delete(self, student_id):
        """Удалить студента"""
        # Сначала удаляем связанные записи
        self.db.execute_query("DELETE FROM grades WHERE student_id = ?", (student_id,))
        self.db.execute_query("DELETE FROM achievements WHERE student_id = ?", (student_id,))
        self.db.execute_query("DELETE FROM students WHERE id = ?", (student_id,))
    
    def add_grade(self, student_id, subject_id, grade, semester, year, teacher=""):
        """Добавить оценку"""
        from datetime import datetime
        query = '''
            INSERT INTO grades (student_id, subject_id, grade, semester, year, date, teacher)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        '''
        self.db.execute_query(query, (
            student_id, subject_id, grade, semester, year,
            datetime.now().strftime("%Y-%m-%d"), teacher
        ))
    
    def add_achievement(self, student_id, title, description, type_, file_path=""):
        """Добавить достижение"""
        from datetime import datetime
        query = '''
            INSERT INTO achievements (student_id, title, description, type, date, file_path)
            VALUES (?, ?, ?, ?, ?, ?)
        '''
        self.db.execute_query(query, (
            student_id, title, description, type_,
            datetime.now().strftime("%Y-%m-%d"), file_path
        ))