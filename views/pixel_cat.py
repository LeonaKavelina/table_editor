from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QWidget)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap, QPainter, QColor, QFont
import random

class PixelCat(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("😺 Пиксельный кот")
        self.setFixedSize(400, 500)
        self.setStyleSheet("""
            QDialog {
                background-color: #2d1b0e;
                border: 3px solid #8b5a2b;
            }
        """)
        
        self.pet_count = 0
        self.animation_frame = 0
        self.cat_state = "idle"  # idle, happy, sleepy, angry
        
        # Создаём пиксельные спрайты
        self.create_pixel_sprites()
        
        self.init_ui()
        
        # Таймер для анимации
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animate_cat)
        self.animation_timer.start(500)  # Меняем каждые 500мс
    
    def create_pixel_sprites(self):
        """Создание пиксельных спрайтов кота"""
        
        # Обычный кот
        self.idle_frames = [
            self.draw_idle_cat(1),
            self.draw_idle_cat(2),
            self.draw_idle_cat(1)
        ]
        
        # Счастливый кот
        self.happy_frames = [
            self.draw_happy_cat(1),
            self.draw_happy_cat(2),
            self.draw_happy_cat(3)
        ]
        
        # Сонный кот
        self.sleepy_frames = [
            self.draw_sleepy_cat(1),
            self.draw_sleepy_cat(2),
            self.draw_sleepy_cat(1)
        ]
        
        # Злой кот
        self.angry_frames = [
            self.draw_angry_cat(1),
            self.draw_angry_cat(2),
            self.draw_angry_cat(3)
        ]
        
        self.current_frames = self.idle_frames
        self.cat_pixmap = self.current_frames[0]
    
    def draw_idle_cat(self, frame):
        """Рисует пиксельного кота в покое"""
        pixmap = QPixmap(300, 300)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setPen(Qt.NoPen)
        
        # Цвета
        brown = QColor(139, 69, 19)
        light_brown = QColor(160, 82, 45)
        pink = QColor(255, 182, 193)
        white = QColor(255, 255, 255)
        black = QColor(0, 0, 0)
        yellow = QColor(255, 255, 0)
        
        # Рисуем пикселями (10x10 пикселей)
        pixel_size = 20
        
        # Уши
        painter.fillRect(100, 50, pixel_size*2, pixel_size*2, brown)
        painter.fillRect(180, 50, pixel_size*2, pixel_size*2, brown)
        
        # Голова
        painter.fillRect(80, 70, pixel_size*7, pixel_size*6, light_brown)
        
        # Глаза
        if frame == 1:
            # Обычные глаза
            painter.fillRect(110, 90, pixel_size, pixel_size*2, white)
            painter.fillRect(170, 90, pixel_size, pixel_size*2, white)
            painter.fillRect(115, 95, pixel_size//2, pixel_size, black)
            painter.fillRect(175, 95, pixel_size//2, pixel_size, black)
        elif frame == 2:
            # Моргает
            painter.fillRect(110, 95, pixel_size*2, pixel_size//2, brown)
            painter.fillRect(170, 95, pixel_size*2, pixel_size//2, brown)
        
        # Нос
        painter.fillRect(145, 110, pixel_size, pixel_size, pink)
        
        # Рот
        painter.fillRect(140, 130, pixel_size*2, pixel_size, pink)
        
        # Усы
        painter.setPen(QColor(100, 100, 100))
        painter.drawLine(100, 110, 60, 100)
        painter.drawLine(100, 120, 60, 120)
        painter.drawLine(200, 110, 240, 100)
        painter.drawLine(200, 120, 240, 120)
        
        painter.end()
        return pixmap
    
    def draw_happy_cat(self, frame):
        """Счастливый кот"""
        pixmap = QPixmap(300, 300)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setPen(Qt.NoPen)
        
        brown = QColor(139, 69, 19)
        light_brown = QColor(160, 82, 45)
        pink = QColor(255, 182, 193)
        white = QColor(255, 255, 255)
        black = QColor(0, 0, 0)
        
        pixel_size = 20
        
        # Уши (радостно торчат)
        painter.fillRect(100, 40, pixel_size*2, pixel_size*2, brown)
        painter.fillRect(180, 40, pixel_size*2, pixel_size*2, brown)
        
        # Голова
        painter.fillRect(80, 60, pixel_size*7, pixel_size*6, light_brown)
        
        # Глаза (большие)
        painter.fillRect(110, 85, pixel_size*2, pixel_size*2, white)
        painter.fillRect(170, 85, pixel_size*2, pixel_size*2, white)
        
        # Зрачки (меняются в зависимости от кадра)
        if frame == 1:
            painter.fillRect(115, 90, pixel_size, pixel_size, black)
            painter.fillRect(175, 90, pixel_size, pixel_size, black)
        elif frame == 2:
            painter.fillRect(118, 93, pixel_size//2, pixel_size//2, black)
            painter.fillRect(178, 93, pixel_size//2, pixel_size//2, black)
        else:
            painter.fillRect(115, 95, pixel_size, pixel_size//2, black)
            painter.fillRect(175, 95, pixel_size, pixel_size//2, black)
        
        # Нос
        painter.fillRect(145, 110, pixel_size, pixel_size, pink)
        
        # Рот (улыбка)
        painter.fillRect(135, 130, pixel_size*3, pixel_size, pink)
        painter.fillRect(130, 140, pixel_size*4, pixel_size, pink)
        
        # Хвост (радостно поднят)
        painter.fillRect(220, 100, pixel_size*2, pixel_size*3, brown)
        painter.fillRect(230, 80, pixel_size, pixel_size*2, brown)
        
        painter.end()
        return pixmap
    
    def draw_sleepy_cat(self, frame):
        """Сонный кот"""
        pixmap = QPixmap(300, 300)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setPen(Qt.NoPen)
        
        brown = QColor(139, 69, 19)
        light_brown = QColor(160, 82, 45)
        pink = QColor(255, 182, 193)
        
        pixel_size = 20
        
        # Уши (вялые)
        painter.fillRect(100, 70, pixel_size*2, pixel_size, brown)
        painter.fillRect(180, 70, pixel_size*2, pixel_size, brown)
        
        # Голова (опущена)
        painter.fillRect(80, 80, pixel_size*7, pixel_size*5, light_brown)
        
        # Глаза (закрыты)
        if frame == 1:
            painter.fillRect(110, 95, pixel_size*2, pixel_size//2, brown)
            painter.fillRect(170, 95, pixel_size*2, pixel_size//2, brown)
        else:
            painter.fillRect(110, 95, pixel_size*2, pixel_size//4, brown)
            painter.fillRect(170, 95, pixel_size*2, pixel_size//4, brown)
        
        # Нос
        painter.fillRect(145, 115, pixel_size, pixel_size, pink)
        
        # Zzz...
        painter.setPen(QColor(200, 200, 200))
        painter.setFont(QFont("Arial", 20))
        if frame == 1:
            painter.drawText(250, 50, "Z")
        elif frame == 2:
            painter.drawText(250, 50, "Zz")
        else:
            painter.drawText(250, 50, "Zzz")
        
        painter.end()
        return pixmap
    
    def draw_angry_cat(self, frame):
        """Злой кот"""
        pixmap = QPixmap(300, 300)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setPen(Qt.NoPen)
        
        brown = QColor(101, 67, 33)
        light_brown = QColor(139, 69, 19)
        pink = QColor(255, 182, 193)
        white = QColor(255, 255, 255)
        black = QColor(0, 0, 0)
        red = QColor(255, 0, 0)
        
        pixel_size = 20
        
        # Уши (злые - острые)
        painter.fillRect(90, 40, pixel_size*2, pixel_size*2, brown)
        painter.fillRect(180, 40, pixel_size*2, pixel_size*2, brown)
        
        # Шерсть дыбом
        painter.fillRect(70, 65, pixel_size, pixel_size, brown)
        painter.fillRect(220, 65, pixel_size, pixel_size, brown)
        
        # Голова
        painter.fillRect(80, 70, pixel_size*7, pixel_size*6, light_brown)
        
        # Глаза (злые)
        painter.fillRect(110, 85, pixel_size*2, pixel_size, white)
        painter.fillRect(170, 85, pixel_size*2, pixel_size, white)
        painter.fillRect(115, 90, pixel_size, pixel_size, black)
        painter.fillRect(175, 90, pixel_size, pixel_size, black)
        
        # Брови (насупленные)
        painter.fillRect(100, 75, pixel_size*3, pixel_size//2, black)
        painter.fillRect(170, 75, pixel_size*3, pixel_size//2, black)
        
        # Нос
        painter.fillRect(145, 110, pixel_size, pixel_size, pink)
        
        # Рот (рычит)
        if frame == 1:
            painter.fillRect(130, 130, pixel_size*3, pixel_size, red)
        elif frame == 2:
            painter.fillRect(125, 130, pixel_size*4, pixel_size, red)
        else:
            painter.fillRect(120, 130, pixel_size*5, pixel_size, red)
        
        # Клыки
        painter.fillRect(140, 125, pixel_size//2, pixel_size, white)
        painter.fillRect(160, 125, pixel_size//2, pixel_size, white)
        
        painter.end()
        return pixmap
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Счётчик поглаживаний
        self.counter_label = QLabel("Поглаживаний: 0")
        self.counter_label.setAlignment(Qt.AlignCenter)
        self.counter_label.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
                background-color: #8b5a2b;
                border-radius: 10px;
            }
        """)
        layout.addWidget(self.counter_label)
        
        # Кот
        self.cat_label = QLabel()
        self.cat_label.setPixmap(self.cat_pixmap)
        self.cat_label.setAlignment(Qt.AlignCenter)
        self.cat_label.setStyleSheet("""
            QLabel {
                background-color: #3d2b1b;
                border: 2px solid #8b5a2b;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        layout.addWidget(self.cat_label)
        
        # Кнопка погладить
        self.pet_btn = QPushButton("🐾 Погладить кота")
        self.pet_btn.setMinimumHeight(50)
        self.pet_btn.setStyleSheet("""
            QPushButton {
                background-color: #ff6b6b;
                color: white;
                border: none;
                border-radius: 25px;
                font-size: 18px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #ff5252;
            }
            QPushButton:pressed {
                background-color: #ff1744;
            }
        """)
        self.pet_btn.clicked.connect(self.pet_cat)
        layout.addWidget(self.pet_btn)
        
        # Статус
        self.status_label = QLabel("Кот смотрит на тебя...")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 14px;
                font-style: italic;
                padding: 5px;
            }
        """)
        layout.addWidget(self.status_label)
        
        # Кнопка закрытия
        close_btn = QPushButton("Закрыть")
        close_btn.setMinimumHeight(40)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #8b5a2b;
                color: white;
                border: none;
                border-radius: 20px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #a67b5b;
            }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)
    
    def animate_cat(self):
        """Анимация кота"""
        self.animation_frame = (self.animation_frame + 1) % len(self.current_frames)
        self.cat_pixmap = self.current_frames[self.animation_frame]
        self.cat_label.setPixmap(self.cat_pixmap)
    
    def pet_cat(self):
        """Погладить кота"""
        self.pet_count += 1
        self.counter_label.setText(f"Поглаживаний: {self.pet_count}")
        
        # Выбираем случайную реакцию
        reactions = [
            ("happy", "😸 Кот довольно мурлычет!"),
            ("happy", "😺 Кот трётся о руку!"),
            ("sleepy", "😴 Кот начинает засыпать..."),
            ("angry", "😾 Кот выпустил когти!"),
            ("happy", "🐱 Кот мурчит как трактор!"),
            ("sleepy", "😌 Кот жмурится от удовольствия"),
        ]
        
        mood, message = random.choice(reactions)
        
        if mood == "happy":
            self.current_frames = self.happy_frames
            self.status_label.setStyleSheet("color: #7cfc00; font-size: 14px;")
        elif mood == "sleepy":
            self.current_frames = self.sleepy_frames
            self.status_label.setStyleSheet("color: #87ceeb; font-size: 14px;")
        elif mood == "angry":
            self.current_frames = self.angry_frames
            self.status_label.setStyleSheet("color: #ff4500; font-size: 14px;")
        
        self.status_label.setText(message)
        self.animation_frame = 0
        
        # Через 3 секунды возвращаемся в обычное состояние
        QTimer.singleShot(3000, self.reset_cat)
    
    def reset_cat(self):
        """Возврат в обычное состояние"""
        self.current_frames = self.idle_frames
        self.status_label.setText("Кот смотрит на тебя...")
        self.status_label.setStyleSheet("color: #ffd700; font-size: 14px;")
        self.animation_frame = 0