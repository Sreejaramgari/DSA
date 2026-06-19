student_name = ""
student_status = ""
def show_menu():
    print("\n-------Attendence tracker--------")
    print("1.Add attendence")
    print("2.view attendence")
    print("3.Exit")
def add_attendence():
    global student_name
    global student_status
    student_name = input("Enter name: ")
    student_status = input("Enter status (present/Absent)")
    print("Attendence added successfully.")
def view_attendence():
    if student_name == "":
        print("No attendence record found")
    else:
        print("\n-----Attendence record-------")
        print(student_name,"_",student_status)
def main():
    while True:
        show_menu()
        choice = input("Enter your choice:")
        if choice == "1":
            add_attendence()
        elif choice == "2":
            view_attendence()
        elif choice == "3":
            print("Exiting the program")
            break
        else:
            print("Invalid choice.Try Again")
main()