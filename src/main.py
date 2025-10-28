import sys
from admin_module import admin_login
from student_module import student_login


def show_main_menu():
    print("######################################")
    print("   COLLEGE STUDENT ADMISSION PORTAL   ")
    print("######################################")
    print("Press 1 for Admin Portal ")
    print("Press 2 for Student Portal ")
    print("Press 3 to Exit")
    print("######################################")

def main():
    while 1 == 1:
        show_main_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            #User Selected to go to Admin Module
            print("Opening Admin Module...")
            #Admin Login function called from admin_module file
            admin_login()
        elif choice == "2":
            print("Opening Student Module...")
            student_login()
        elif choice == "3":
            print("Exiting Student Admission Portal.")
            sys.exit()
        else:
            print("Invalid input.\n")

if __name__ == "__main__":
    main()