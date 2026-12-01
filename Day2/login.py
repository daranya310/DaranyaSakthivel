username="student"
password="student@24"
enter_username=input("Enter username:")
enter_password=input("Enter password:")
username_correct = enter_username==username
password_correct = enter_password==password
login_success=username_correct and password_correct
print("Username correct:",username_correct)
print("Login successful:",login_success)
