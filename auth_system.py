# registration\login
import hashlib
import secrets
import json
from pathlib import Path
USERS_FILE = Path('users.json')


def load_users():
    if not USERS_FILE.exists():
        return {}
    with USERS_FILE.open('r', encoding='utf-8') as file:
        return json.load(file)


def save_users(users):
    with USERS_FILE.open('w', encoding='utf-8') as file:
        json.dump(users, file, indent=4, ensure_ascii=False)


def create_hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)
    hashed_password = hashlib.pbkdf2_hmac(
        "sha256", password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return {'salt': salt, 'hash': hashed_password.hex()}


def register_user(users):
    while True:
        print('Welcome to the registration menu')
        name = input('Write your Name: ').strip().lower()
        sur_name = input('Write your Surname: ').strip().lower()
        if not name.isalpha() or not sur_name.isalpha():
            print('Name and Surname must contain only letters!')
            continue
        break
    while True:
        try:
            age = int(input('Enter your Age:'))
            if age < 18:
                print('Age must be 18 or older!')
                continue
        except ValueError as e:
            print(f"Error {e}")
            print('Please enter only Numbers!')
            continue
        break
    while True:
        login = input('Come up with a login: ').lower().strip()
        allowed_chars = '.', '_'
        if not login:
            print('Login cannot be empty')
            continue
        if login in users:
            print('Login is already taken!')
            continue
        if " " in login:
            print('Login cannot contain spaces!')
            continue
        if len(login) < 3 or len(login) > 15:
            print('Login must be between 3 and 15 characters!')
            continue
        if not all(char.isalnum() or char in allowed_chars for char in login):
            print('Login can only contain letters, digits,".""_"')
            continue
        if " " in login:
            print('Login cannot contain spaces!')
            continue
        break
    while True:

        password = input('Write your password: ')
        has_letter = any(char.isalpha() for char in password)
        has_digit = any(char.isdigit() for char in password)
        psw_lower = password.lower()
        if len(password) < 8:
            print('The password is too schort, min 8 characters!')
            continue
        if not all(char.isalnum() or char in allowed_chars for char in password):
            print('Password can only contain letters, digits,".""_"')
            continue
        if not has_digit or not has_letter:
            print('Password must contain both letters and digits!')
            continue
        if name in psw_lower or sur_name in psw_lower or login in psw_lower:
            print('Password cannot contain your Name, Surname or Login!!!')
            continue
        if not any(char.isupper() for char in password):
            print('Password must contain oneuppercase letter !!!')
            continue
        break
    password_data = create_hash_password(password)
    users[login] = {
        'name': name,
        'surname': sur_name,
        'age': age,
        'salt': password_data['salt'],
        'hash': password_data['hash'],
    }
    save_users(users)
    print(f"User {login} registered successfully!!!!")


def login_user(users):
    while True:
        login = input('Enter your Login: ').lower().strip()

        if login == 0:
            print('Try again')
            continue
        user_data = users.get(login)
        if user_data == None:
            print('Invalid login or password! Try again.')
            continue
        break
    while True:
        password = input('Enter your password: ')
        check_data = create_hash_password(password, salt=user_data['salt'])
        if check_data['hash'] == user_data['hash']:
            print(f"Welcome back, {user_data['name']}!!!")
        else:
            print('Invalid login or password!!!; Try again.')
            continue
        break


users = load_users()
while True:
    print('Hello, do you have an accaunt?')
    choise = input('Write (Yes;No)').lower().strip()
    if choise not in ('yes', 'no'):
        print('Please write only yes or no!!!')
        continue
    break
if choise == 'yes':
    login_user(users)
else:
    register_user(users)
