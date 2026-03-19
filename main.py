import sys
from PyQt5.QtWidgets import QApplication, QDialog
from views.auth_dialog import AuthDialog
from views.main_window import MainWindow
from controllers.auth_controller import AuthController
from database import Database

def main():
    app = QApplication(sys.argv)
    
    # Подключаем БД
    db = Database()
    
    while True:
        auth_controller = AuthController()
        auth_dialog = AuthDialog(auth_controller)
        
        if auth_dialog.exec_() == AuthDialog.Accepted:
            user = auth_controller.get_current_user()
            # Передаём БД в главное окно
            window = MainWindow(user, auth_controller, db)
            window.show()
            app.exec_()
        else:
            break
    
    db.close()
    sys.exit()

if __name__ == "__main__":
    main()