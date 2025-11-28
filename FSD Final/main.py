import student
import admin

def university_system():
    while True:
        print("\033[96mThe University System\033[0m")
        choice = input("\033[96m(A)dmin (S)tudent, or (X) to exit: \033[0m").lower()
        if choice == 'a':
            admin.Admin.main()
        elif choice == 's':
            student.StudentSystem()
        elif choice == 'x':
            print("\033[93mThank You\033[0m")
            exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    university_system()