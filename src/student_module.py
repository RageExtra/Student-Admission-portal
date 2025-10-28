from utils import *

def student_login():
    print("\n=== Student Login ===")
    student_id = input("Enter your Student ID: ").strip()
    email = input("Enter your registered Contact: ").strip()

    with open(STUDENT_FILE, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["StudentID"] == student_id and row["Contact"].lower() == email.lower():
                print(f"\nWelcome, {row['Name']}!")
                student_menu(row)
                return
    print("Invalid credentials. Please try again.\n")

def student_menu(student):
    while True:
        print("\n=== Student Menu ===")
        print("1. View Personal Details")
        print("2. Check Admission Status")
        print("3. Logout")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            view_personal_details(student)
        elif choice == "2":
            print("Student Certificate page under development")
            #print_admission_certificate(student)
        elif choice == "3":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice. Try again.\n")

def view_personal_details(student):
    print("\n=== Student Details ===")
    for key, value in student.items():
        print(f"{key}: {value}")
