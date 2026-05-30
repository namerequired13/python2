

class Student:
    def __init__(self, student_id, name, grade):
        self.id    = student_id
        self.name  = name
        self.grade = grade
        self.next  = None




class StudentLinkedList:
    def __init__(self):
        self.head = None


    def add_student(self, student_id, name, grade):
        new_node = Student(student_id, name, grade)


        if self.head is None:
            self.head = new_node
            print(f"\n  Student '{name}' added successfully.")
            return


        current = self.head
        while current:
            if current.id == student_id:
                print(f"\n   Student with ID {student_id} already exists.")
                return
            current = current.next


        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        print(f"\n   Student '{name}' added successfully.")


    def search_student(self, student_id):
        current = self.head
        while current:
            if current.id == student_id:
                print(f"\n   Student found:")
                print(f"     {'ID':<10} {'Name':<20} {'Grade'}")
                print(f"     {'-'*40}")
                print(f"     {current.id:<10} {current.name:<20} {current.grade}")
                return
            current = current.next
        print(f"\n   No student found with ID {student_id}.")


    def delete_student(self, student_id):

        if self.head is None:
            print("\n   The list is empty. Nothing to delete.")
            return


        if self.head.id == student_id:
            removed_name = self.head.name
            self.head = self.head.next
            print(f"\n   Student '{removed_name}' (ID: {student_id}) deleted successfully.")
            return


        previous = self.head
        current  = self.head.next
        while current:
            if current.id == student_id:
                previous.next = current.next
                print(f"\n   Student '{current.name}' (ID: {student_id}) deleted successfully.")
                return
            previous = current
            current  = current.next

        print(f"\n   No student found with ID {student_id}.")


    def display_all(self):
        if self.head is None:
            print("\n  No student records found.")
            return

        print("\n ")
        print("STUDENT RECORDS")
        print("  ")
        print(f" {'ID':<10} {'Name':<20} {'Grade':<6} ")
        print("  ")

        current = self.head
        while current:
            print(f"  {current.id:<10} {current.name:<20} {current.grade:<6} ")
            current = current.next

        print(" ")




def print_menu():
    print("\n ")
    print("STUDENT RECORD MANAGER")
    print(" ")
    print("1. Add Student")
    print("2. Search Student by ID")
    print("3. Delete Student")
    print("4. Display All Students")
    print("5. Exit")
    print("  ")


def get_int(prompt):
    """Helper: keeps asking until the user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    registry = StudentLinkedList()


    registry.add_student(1001, "Alice Johnson",  "A")
    registry.add_student(1002, "Brian Carter",   "B+")
    registry.add_student(1003, "Carmen Reyes",   "A-")

    while True:
        print_menu()
        choice = get_int("  Select an option (1-5): ")


        if choice == 1:
            sid   = get_int("  Enter Student ID   : ")
            name  = input("  Enter Student Name  : ").strip()
            grade = input("  Enter Student Grade : ").strip()
            if not name or not grade:
                print("\n  Name and grade cannot be blank.")
            else:
                registry.add_student(sid, name, grade)


        elif choice == 2:
            sid = get_int("  Enter Student ID to search: ")
            registry.search_student(sid)


        elif choice == 3:
            sid = get_int("  Enter Student ID to delete: ")
            registry.delete_student(sid)


        elif choice == 4:
            registry.display_all()


        elif choice == 5:
            print("\n  Goodbye! Exiting Student Record Manager.\n")
            break

        else:
            print("\n  Invalid option. Please choose between 1 and 5.")


main()
