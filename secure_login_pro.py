import hashlib
import json
import time
import os

DB_FILE = "users.json"
login_attempts = {}

# تحميل البيانات
def load_users():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {}

# حفظ البيانات
def save_users(users):
    with open(DB_FILE, "w") as f:
        json.dump(users, f)

# تشفير كلمة المرور
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

users = load_users()

# تسجيل مستخدم
def register():
    username = input("Enter username: ")
    
    if username in users:
        print("User already exists ❌")
        return
    
    password = input("Enter password: ")

    if len(password) < 6:
        print("Password too weak ❌ (min 6 chars)")
        return

    users[username] = hash_password(password)
    save_users(users)

    print("User registered successfully ✅")

# تسجيل الدخول
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # حماية brute force
    if username in login_attempts:
        if login_attempts[username]["count"] >= 3:
            if time.time() - login_attempts[username]["time"] < 30:
                print("Account locked temporarily ❌ Try later")
                return
            else:
                login_attempts[username] = {"count": 0, "time": 0}

    hashed = hash_password(password)

    if username in users and users[username] == hashed:
        print("Login successful ✅")
        login_attempts[username] = {"count": 0, "time": 0}
    else:
        print("Invalid credentials ❌")

        if username not in login_attempts:
            login_attempts[username] = {"count": 1, "time": time.time()}
        else:
            login_attempts[username]["count"] += 1
            login_attempts[username]["time"] = time.time()

# القائمة الرئيسية
while True:
    print("\n===== Secure Login System =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid choice ❌")
