from auth import login_user

if __name__ == "__main__":
    print("=== Запуск приложения ===")
    user = input("Введите логин: ")
    pwd = input("Введите пароль: ")
    
    if login_user(user, pwd):
        print("Добро пожаловать в систему!")
    else:
        print("Доступ отклонен.")
