import logging

logging.basicConfig(level=logging.INFO)

def login_user(username, password):
    logging.info(f"Попытка входа для пользователя: {username}")
    if username == "admin" and password == "secret123":
        logging.info("Авторизация успешна!")
        return True
    logging.warning("Неверный логин или пароль!")
    return False
