import csv
import json
import main

class Admin:
    def __init__(self):
        self.students = self.load_students("students.csv")

    def load_students(self, file_path):
        students = []
        with open(file_path, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Parse the JSON subjects data
                try:
                    subjects = json.loads(row['Subjects'].replace('""', '"'))
                except json.JSONDecodeError:
                    print(f"Error decoding JSON for student ID {row['ID']}: {row['Subjects']}")
                    subjects = []
                row['Subjects'] = subjects
                students.append(row)
        return students

    def get_mark_by_id(self, student_id, subject_id):
        student = next((s for s in self.students if s['ID'] == student_id), None)
        if student:
            subjects = student['Subjects']
            mark = next((subject['mark'] for subject in subjects if subject.get('SubjectID') == subject_id), None)
            return float(mark) if mark is not None else None
        else:
            return None

    def save_students(self, file_path):
        with open(file_path, mode='w', newline='') as file:
            writer = csv.writer(file)
            if self.students:
                header = self.students[0].keys()
                writer.writerow(header)
                for student in self.students:
                    # Convert the Subjects back to JSON string
                    student_copy = student.copy()
                    student_copy['Subjects'] = json.dumps(student['Subjects']).replace('"', '""')
                    writer.writerow(student_copy.values())

    @staticmethod
    def main():
        admin = Admin()

        while True:
            inpt = input("\033[96mAdmin System (c/g/p/r/s/x): \033[0m")
            choice = inpt

            if choice == "c":
                admin.clear_studentsdata()

            elif choice == "g":
                admin.gradegrouping()

            elif choice == "p":
                admin.partition()

            elif choice == "r":
                student_id = input("Enter Student ID to remove: ")
                admin.remove_student_by_id(student_id)

            elif choice == "s":
                admin.studentlist()
            
            elif choice == "x":
                main.university_system()
                
            else:
                print("Invalid option. Please try again.")

    def remove_student_by_id(self, student_id):
        student_exists = any(student for student in self.students if student["ID"] == student_id)
        if student_exists:
            self.students = [student for student in self.students if student["ID"] != student_id]
            self.save_students("students.csv")
            print(f"\033[93mRemoving Student {student_id} Account\033[0m")
        else:
            print(f"\033[91mStudent {student_id} does not exist\033[0m")

    def clear_studentsdata(self):
        confirmation = input("\033[91mAre you sure you want to clear the database (Y)ES/(N)O: \033[0m")
        if confirmation == "Y":
            self.students = []
            self.save_students("students.csv")
            print("\033[93mStudents database cleared.\033[0m")
        else:
            return
        
    def studentlist(self):
        if self.students:
            print("\033[93mStudent List:\033[0m")
            for student in self.students:
                print(f"{student['Name']} :: {student['ID']} --> Email: {student['Email']}")
            print()
        else:
            print(" <Nothing to Display> ")

    def calculate_grade(self, mark):
        if mark >= 85:
            return "HD"
        elif mark >= 75:
            return "D"
        elif mark >= 65:
            return "C"
        elif mark >= 50:
            return "P"
        else:
            return "F"
        
    def gradegrouping(self):
        if self.students:
            grade_groups = {"HD": [], "D": [], "C": [], "P": [], "F": []}

            for student in self.students:
                marks = []
                for subject in student['Subjects']:
                    mark = subject.get('mark')
                    if mark is not None:
                        marks.append(float(mark))
                
                if marks:
                    average_mark = sum(marks) / len(marks)
                    overall_grade = self.calculate_grade(average_mark)
                    grade_groups[overall_grade].append({"student": student, "average_mark": average_mark})

            print("\033[93mGrade Grouping\033[0m")
            for grade, student_data in grade_groups.items():
                if student_data:
                    print(f"{grade} -->")
                    for data in student_data:
                        student = data["student"]
                        average_mark = data["average_mark"]
                        print(f"[{student['Name']} :: {student['ID']} --> GRADE: {grade} - MARK: {average_mark}]")
        else:
            print("< Nothing to Display >")

    def partition(self):
        if self.students:
            print("\033[93mPASS/FAIL Partition\033[0m")

            passed_students = []
            failed_students = []

            for student in self.students:
                marks = []
                for subject in student['Subjects']:
                    mark = subject.get('mark')
                    if mark is not None:
                        marks.append(float(mark))

                if marks:
                    average_mark = sum(marks) / len(marks)
                    overall_grade = self.calculate_grade(average_mark)
                    
                    if overall_grade in ["HD", "D", "C", "P"]:
                        passed_students.append((student, overall_grade, average_mark))
                    else:
                        failed_students.append((student, overall_grade, average_mark))
            
            print("FAIL -->")
            for student, grade, mark in failed_students:
                print(f"{student['Name']} :: {student['ID']} --> GRADE: {grade} - MARK: {mark}")

            print("\nPASS -->")
            for student, grade, mark in passed_students:
                print(f"{student['Name']} :: {student['ID']} --> GRADE: {grade} - MARK: {mark}")
        else:
            print("< Nothing to Display >")

if __name__ == "__main__":
    Admin.main()