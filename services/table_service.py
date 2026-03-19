from PyQt5.QtWidgets import QTableWidgetItem
from PyQt5.QtCore import Qt

class TableService:
    @staticmethod
    def create_table_item(value):
        item = QTableWidgetItem(str(value))
        item.setTextAlignment(Qt.AlignCenter)
        return item
    
    @staticmethod
    def get_example_data():
        return [
            ["Федоренко Полина", "18", "Ярцево"],
            ["Александра Малышева", "30", "Санкт-Петербург"],
            ["Анна Сидорова", "20", "Казань"],
            ["Тимофей Бухмиллер", "19", "Красноярск"],
            ["Алексей Лугов", "22", "Новосибирск"]
        ]