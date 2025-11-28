#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 17 21:37:43 2024

@author: shruthisantosh
"""

import re
import os
import csv
import random
import json
from colorama import Fore, Style, init
from student_course_system import student_course_menu  # Import the function

# Initialize colorama with strip=False to prevent stripping ANSI codes in Jupyter qtconsole
init(strip=False, autoreset=True)

# Database file paths
STUDENTS_FILE = "students.csv"
SUBJECTS_FILE = "subjects.csv"

class Utils:
    EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@university\.com$'
    PASSWORD_REGEX = r'^[A-Z][a-zA-Z]{5,}[0-9]{3,}$'

class Student:
    def __init__(self, id, name, email, password, subjects=None):
        self.id = id
        self.name = name
        self.email = email.strip().lower()  # Normalize email
        self.password = password
        self.subjects = subjects if subjects else []

class Database:
    FILE_PATH = 'students.csv'

    @staticmethod
    def load_data():
        students = []
        if not os.path.exists(Database.FILE_PATH):
            return students
        with open(Database.FILE_PATH, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    subjects = json.loads(row['Subjects'].replace('""', '"')) if 'Subjects' in row else []
                    students.append(Student(row['ID'], row['Name'], row['Email'], row['Password'], subjects))
                except (json.JSONDecodeError, KeyError) as e:
                    print(f"Error reading row: {row} - {str(e)}")
                    continue
        return students

    @staticmethod
    def save_data(students):
        with open(Database.FILE_PATH, 'w', newline='') as file:
            fieldnames = ['ID', 'Name', 'Email', 'Password', 'Subjects']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for student in students:
                student_data = {
                    'ID': student.id,
                    'Name': student.name,
                    'Email': student.email,
                    'Password': student.password,
                    'Subjects': json.dumps(student.subjects).replace('"', '""')
                }
                writer.writerow(student_data)

    @staticmethod
    def find_student(email):
        email = email.strip().lower()  # Normalize email for comparison
        students = Database.load_data()
        for student in students:
            if student.email == email:
                return student
        return None

    @staticmethod
    def add_student(student):
        students = Database.load_data()
        students.append(student)
        Database.save_data(students)

class StudentSystem:
    def __init__(self):
        self.run()

    def run(self):
        while True:
            print(Fore.CYAN + "        Student System Menu")
            print(Fore.CYAN + "        (l) login")
            print(Fore.CYAN + "        (r) register")
            print(Fore.CYAN + "        (x) exit")
            choice = input(Fore.CYAN + "        Choose an option: ").strip().lower()
            if choice == 'l':
                self.login()
            elif choice == 'r':
                self.register()
            elif choice == 'x':
                print(Fore.YELLOW + "        Exiting the system. Goodbye!")
                break
            else:
                print(Fore.RED + "        Invalid option. Please try again.")

    def register(self):
        print(Fore.GREEN + "        Student Sign Up")
        name = input(Fore.WHITE + "        Enter your name: ").strip()
        email = input(Fore.WHITE + "        Enter your email: ").strip().lower()
        password = input(Fore.WHITE + "        Enter your password: ").strip()

        if not re.match(Utils.EMAIL_REGEX, email):
            print(Fore.RED + "        Invalid email format. Must be in the format 'name@university.com'.")
            return

        if not re.match(Utils.PASSWORD_REGEX, password):
            print(Fore.RED + "        Invalid password format. Password must start with an uppercase letter, have at least 6 letters, and be followed by at least 3 digits.")
            return

        if Database.find_student(email):
            print(Fore.RED + "        A student with this email already exists.")
            return

        student_id = str(random.randint(1, 999999)).zfill(6)
        student = Student(student_id, name, email, password)
        Database.add_student(student)
        print(Fore.YELLOW + Style.BRIGHT + f"        Student {name} registered successfully with ID {student.id}.")

    def login(self):
        print(Fore.GREEN + "        Student Login")
        email = input(Fore.WHITE + "        Enter your email: ").strip().lower()
        password = input(Fore.WHITE + "        Enter your password: ").strip()

        student = Database.find_student(email)
        if student:
            if student.password == password:
                print(Fore.YELLOW + Style.BRIGHT + f"        Welcome, {student.name}! You have successfully logged in.")
                student_course_menu(student)  # Call the student_course_menu function
            else:
                print(Fore.RED + "        Incorrect password.")
        else:
            print(Fore.RED + "        No account found with this email.")

if __name__ == "__main__":
    StudentSystem()
