import tkinter as tk
import csv
import json
from tkinter import messagebox

STUDENTS_FILE = "students.csv"
SUBJECTS_FILE = "subjects.csv"

class UniversityGUI:
    def __init__(self, master):
        self.master = master
        self.master.geometry("300x300")
        self.master.title("University GUI")
        self.master.configure(bg='#607b8d')
        self.master.resizable(False, False)

        self.label_email = tk.Label(self.master, text="Email:", bg='#607b8d', fg='white')
        self.label_email.pack(pady=5)
        self.entry_email = tk.Entry(self.master)
        self.entry_email.pack(pady=5)

        self.label_password = tk.Label(self.master, text="Password:", bg='#607b8d', fg='white')
        self.label_password.pack(pady=5)
        self.entry_password = tk.Entry(self.master, show="*")
        self.entry_password.pack(pady=5)

        self.login_button = tk.Button(self.master, text="Login", bg="#252525", fg="#ffc107",
                                      font="Helvetica 12 bold", command=self.login)
        self.login_button.pack(pady=5)

        self.login_status = tk.Label(self.master, text="", bg='#607b8d', fg='white')
        self.login_status.pack(pady=5)

    def login(self):
        email = self.entry_email.get()
        password = self.entry_password.get()

        if self.authenticate(email, password):
            self.proceed_after_login(email)
        else:
            messagebox.showerror("Error", "Login failed. Please check your email or password again.")

    def authenticate(self, email, password):
        with open(STUDENTS_FILE, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row['Email'] == email and row['Password'] == password:
                    return True
        return False

    def proceed_after_login(self, email):
        self.master.withdraw()
        EnrolmentWindow(self.master, email)

class EnrolmentWindow(tk.Toplevel):
    def __init__(self, master, email):
        super().__init__(master)
        self.email = email
        self.subjects = load_subjects()
        self.enrolled_subjects = []
        self.max_subjects = 4

        self.title("Enrolment")
        self.geometry("400x300")
        self.configure(bg='#607b8d')

        self.label_welcome = tk.Label(self, text=f"Welcome, {self.email}", bg='#607b8d', fg='white')
        self.label_welcome.pack()

        self.label_subject = tk.Label(self, text="Enter Subject ID", bg='#607b8d', fg='white')
        self.label_subject.pack()
        self.entry_subject = tk.Entry(self)
        self.entry_subject.pack()

        self.enrol_button = tk.Button(self, text="Enrol", bg="#252525", fg="#ffc107",
                                      font="Helvetica 12 bold", command=self.enrol_subject)
        self.enrol_button.pack()

        self.subject_listbox = tk.Listbox(self)
        self.subject_listbox.pack()

        self.load_student_data()

    def load_student_data(self):
        with open(STUDENTS_FILE, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Email'] == self.email:
                    self.enrolled_subjects = json.loads(row['Subjects'])

        for subject in self.enrolled_subjects:
            subject_name = next((s['Subject'] for s in self.subjects if s['SubjectID'] == subject['SubjectID']), None)
            self.subject_listbox.insert(tk.END, f"{subject['SubjectID']}: {subject_name}")

    def enrol_subject(self):
        subject_id = self.entry_subject.get()
        if len(self.enrolled_subjects) < self.max_subjects:
            if any(subject['SubjectID'] == subject_id for subject in self.subjects):
                if any(enrolled['SubjectID'] == subject_id for enrolled in self.enrolled_subjects):
                    messagebox.showerror("Error", "You are already enrolled in this subject")
                else:
                    subject_name = next((s['Subject'] for s in self.subjects if s['SubjectID'] == subject_id), None)
                    self.enrolled_subjects.append({'SubjectID': subject_id, 'mark': 0})
                    self.subject_listbox.insert(tk.END, f"{subject_id}: {subject_name}")
                    self.entry_subject.delete(0, tk.END)
                    self.update_student_subjects()
            else:
                messagebox.showerror("Error", "Invalid Subject ID")
        else:
            messagebox.showerror("Error", "Cannot enrol in more than 4 subjects")

    def update_student_subjects(self):
        students = []
        with open(STUDENTS_FILE, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[2] == self.email:
                    row[4] = json.dumps(self.enrolled_subjects) 
                students.append(row)

        with open(STUDENTS_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(students)

def load_subjects():
    subjects = []
    with open(SUBJECTS_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            subjects.append(row)
    return subjects

def main():
    root = tk.Tk()
    app = UniversityGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
