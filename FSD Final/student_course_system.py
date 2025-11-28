import csv
import json
from colorama import Fore, Style, init
import re

# Initialize colorama
init(autoreset=True)

# Database file paths
STUDENTS_FILE = "students.csv"
SUBJECTS_FILE = "subjects.csv"

# Function to enroll in a subject
def enroll(student):
    # Load subjects from CSV
    subjects = load_subjects()
    
    # Parse current subjects of the student
    current_subjects = student.subjects

    # Check if enrolled subjects has reached 4 
    if len(current_subjects) == 4:
        print(Fore.RED + "Students are allowed to enroll in 4 subjects only")
        return

    # Display available subjects for enrollment
    print("Available subjects for enrollment:")
    for subject in subjects:
        print(f"{subject['SubjectID']}: {subject['Subject']}")

    # Input subject ID for enrollment
    subject_id = input("Enter the SubjectID to enroll: ")

    # Check if subject ID is valid
    if subject_id not in [subject['SubjectID'] for subject in subjects]:
        print(Fore.RED + "Invalid subject ID.")
        return

    # Check if student is already enrolled in the subject
    if any(subject['SubjectID'] == subject_id for subject in current_subjects):
        print(Fore.RED + "You are already enrolled in this subject.")
        return

    # Add subject to student's subjects
    current_subjects.append({'SubjectID': subject_id, 'mark': 0})

    # Update student's subjects in CSV
    student.subjects = current_subjects
    update_student_subjects(student)

    print(Fore.YELLOW + f"You are now enrolled in {len(current_subjects)} out of 4 subjects.")

# Function to remove a subject
def remove_subject(student):
    subject_id = input("Enter the SubjectID to remove: ")
    current_subjects = student.subjects
    for subject in current_subjects:
        if subject['SubjectID'] == subject_id:
            current_subjects.remove(subject)
            student.subjects = current_subjects
            update_student_subjects(student)
            print(Fore.RED + "Subject removed successfully.")
            return
    print(Fore.RED + "Subject not found.")

# Function to load subjects from CSV
def load_subjects():
    subjects = []
    try:
        with open(SUBJECTS_FILE, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                subjects.append(row)
    except FileNotFoundError:
        pass
    return subjects

# Function to update student subjects in CSV
def update_student_subjects(student):
    students = []
    try:
        with open(STUDENTS_FILE, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[2] == student.email:  # Find student by email
                    row[4] = json.dumps(student.subjects)  # Update subjects
                students.append(row)
    except FileNotFoundError:
        pass

    with open(STUDENTS_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(students)

# Function to handle student course menu
def student_course_menu(student):
    while True:
        print(Fore.CYAN + "The Student Course System")
        choice = input(Fore.GREEN + "(c) change password\n(e) enroll\n(r) remove\n(s) show subjects\n(x) exit\n").lower()
        if choice == 'c':
            change_password(student)
        elif choice == 'e':
            enroll(student)
        elif choice == 'r':
            remove_subject(student)
        elif choice == 's':
            print(parse_subjects_data(student.subjects))
        elif choice == 'x':
            break
        else:
            print(Fore.RED + "Invalid choice. Please try again.")

# Function to change password
def change_password(student):
    print(Fore.YELLOW + "Updating Password")
    new_password = input("New password: ")

    # Ensure password meets the specified criteria
    if not re.match(r'^(?=.*[A-Z])[A-Za-z]{6,}[0-9]{3,}$', new_password):
        print(Fore.RED + "Password must start with an uppercase letter, have at least 6 letters, and be followed by at least 3 digits.")
        return

    confirm_new_password = input("Confirm password: ")

    # Check if the new password and confirmation match
    if new_password == confirm_new_password:
        # Update the password
        student.password = new_password
        update_student_password(student)
        print(Fore.GREEN + "Password changed successfully.")
    else:
        print(Fore.RED + "Passwords do not match - try again.")

# Function to update student password in CSV
def update_student_password(student):
    students = []
    try:
        with open(STUDENTS_FILE, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[2] == student.email:  # Find student by email
                    row[3] = student.password  # Update password
                students.append(row)
    except FileNotFoundError:
        pass

    with open(STUDENTS_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(students)

# Function to parse subjects data
def parse_subjects_data(subjects_data):
    subjects = subjects_data  # No need to parse JSON if it's already a list
    subjects_list = Fore.YELLOW + f"Showing {len(subjects)} subjects\n"
    for subject in subjects:
        subjects_list += f"[ SubjectID:: {subject['SubjectID']} -- Mark = {subject['mark']} -- grade = {get_grades(subject['mark'])} ]\n"
    return subjects_list

# Function to get grades
def get_grades(mark):
    markInt = int(mark)
    if markInt >= 85:
        return "HD"
    elif markInt >= 75:
        return "D"
    elif markInt >= 65:
        return "C"
    elif markInt >= 50:
        return "P"
    else:
        return "F"