import sys
from PyQt5.QtWidgets import QApplication
from views.auth_dialog import AuthDialog
from views.main_window import MainWindow
from controllers.auth_controller import AuthController

def main():
    app = QApplication(sys.argv)
    
    while True:
        auth_controller = AuthController()
        auth_dialog = AuthDialog(auth_controller)
        
        if auth_dialog.exec_() == AuthDialog.Accepted:
            user = auth_controller.get_current_user()
            window = MainWindow(user, auth_controller)  # Передаем auth_controller
            window.show()
            app.exec_()
        else:
            break
    
    sys.exit()

if __name__ == "__main__":
    main()