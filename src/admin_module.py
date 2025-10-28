from utils import *

def admin_login():
    print("\n=== Admin Login ===")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    #print(hash_password(password))
    login_status = common_login(ADMIN_FILE,username, password)
    if login_status:
        print("\n##### Admin Login Successful #####")
        admin_menu()
    else:
        print("\n##### Admin Login Failed #####")
        return

def admin_menu():
    while True:
        print("\n#### Admin Menu ####")
        print("1. View all students")
        print("2. Add new student")
        print("3. Delete student record")
        print("4. Logout")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            view_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    admin_login()
