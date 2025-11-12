from utils.db_setup import setup_db
from ui.login_window import open_login_window

if __name__ == "__main__":
    setup_db()
    open_login_window()
