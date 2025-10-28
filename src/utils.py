import csv
import bcrypt

ADMIN_FILE = "../data/admins.csv"
STUDENT_FILE = "../data/students.csv"
BRANCH_FILE = "../data/branches.csv"

#Function for hashing user entered password and returning it
def hash_password(password):
    bytes = password.encode('utf-8')
    print(bytes)
    salt = bcrypt.gensalt()
    print(salt)
    hashed_pw = bcrypt.hashpw(bytes, salt)
    print(hashed_pw)
    return hashed_pw

#Function for comparing user entered plain and stored hashed password
def check_password(entered_password, stored_password):
    #Encoding Passwords to UTF-8 bytes format
    if isinstance(entered_password, str):
        #print("Encoding Password 1...")
        entered_password = entered_password.encode('utf-8')
    if isinstance(stored_password, str):
        #print("Encoding Password 2...")
        stored_password = stored_password.encode('utf-8')

    #Checking the password entered by user with the hashed stored password.
    if bcrypt.checkpw(entered_password, stored_password):
        #print("Password Matched")
        return True
    else:
        #print("Password Not Matched")
        return False

#Common Login Validator function for both admin
def common_login(path, username, password):
    flag=0
    with open(path, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["UserName"] == username and check_password(password,row["PasswordHash"]):
                print(f"\nWelcome, {row['FullName']}!")
                flag=1
    if flag==0:
        return False
    else:
        return True


#Function to view all students
def view_students():
    with open(STUDENT_FILE, newline='') as file:
        reader = csv.DictReader(file)
        print("\nList of Registered Students:")
        for row in reader:
            print(f"{row['StudentID']} - {row['Name']} - {row['BranchID']}")

#Functions to add a new student. A is used to append and not overwrite
#Student ID can also be assigned automatically if needed
#It would avoid redundant IDs
def add_student():
    with open(STUDENT_FILE, "a", newline='') as file:
        fieldnames = ["StudentID", "Name", "Age", "Gender", "Contact", "Aadhaar", "AdmissionDate", "BranchID"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        print("\nEnter new student details:")
        row = {f: input(f"{f}: ").strip() for f in fieldnames}
        writer.writerow(row)
        print("Student record added successfully!\n")

#Function to delete a student
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    students = []
    #Reading the file and saving the records to a list, the one to be deleted is not stored
    with open(STUDENT_FILE, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["StudentID"] != student_id:
                students.append(row)
    #Storing the updated list to the file. W is used to write and not append.
    #All previous records in the file are deleted and new are added.
    with open(STUDENT_FILE, "w", newline='') as file:
        writer = csv.DictWriter(file, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(students)

    print("Student record deleted (if found).\n")
