"""
Student Console Record Manager 
 Features:
 1.Class based Manager
 2.Basic Operations: Add Student, Vire, Search by name,Update Student Marks, Delete Student Record,Save Record in file
 3.Handling Invalid Inputs

 
"""

STUDENT_FILE =" student_records.txt"

class Student_manger:
    def __init__(self):
        self.records=self.load_records() 
        
    def load_records(self):
        records={}
        try:
            with open(STUDENT_FILE,"r") as f:
                for line in f: #loop to read line of file and split the line 
                    line=line.strip()
                    if line:
                        name,marks=line.split(",")
                        records[name]=float(marks)
        except FileNotFoundError:
            print("No existing records found. Starting with an empty record.")
        return records
    def save_records(self):
        with open(STUDENT_FILE,"w") as f:
            for name,marks in self.records.items():
                f.write(f"{name},{marks}\n")


    
    def get_number(self,message):
        while True:
            value= input(message)
            try:
                return float(value)
            except:
                print("Enter the valid marks !")
    def get_name(self,message):
   
            name= input(message)
            return str(name)
    def get_result(self,choice):
       
        if choice == "1":
            name=self.get_name("Enter the student name: ")
            marks=self.get_number("Enter the student marks: ")
            self.add_student(name, marks)
        elif choice == "2":
            self.view_student()
        elif choice == "3":
            name=self.get_name("Enter the student name: ")
            self.search_student(name)
        elif choice == "4":
            name=self.get_name("Enter the student name: ")
            marks=self.get_number("Enter the student marks: ")
            self.update_student(name, marks)
        elif choice == "5":
            self.delete_record()
        else:
            print ("Invalid choice ! Please choose a valid option (1-5).")
         
    
    def add_student(self, name, marks):
        self.records[name] = marks
        print(f"Student {name} with marks {marks} added successfully.") 


    def search_student(self,name):
        if name in self.records:
            print(f"Student found: Name: {name}, Marks: {self.records[name]}")
        else:
            print("Student not found.")
    def update_student(self,name,marks):
        if name in self.records:
            self.records[name] = marks
            print(f"Student {name} updated successfully.")
        else:
            print("Student not found.")
    def delete_record(self):
        name=self.get_name("Enter the student name to delete: ")
        if name in self.records:
            del self.records[name]
            print(f"Student {name} deleted successfully.")
        else:
            print("Student not found.")
    def view_student(self):
        if not self.records:
            print("No student records found.")
        else:
            print("Student Records:")
            for name,marks in self.records.items():
                print(f"Name: {name}, Marks: {marks}")
                  
        pass


def main():
    std=Student_manger()

    while True:
        print("\nStudent Console Record Manager")
        print("1. Add Student")
        print("2. View Student Details")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student Record")
        print("6. Save and Exit")

        choice = input("Choose an option: (1-6)")
        if choice in ["1" ,"2","3","4" ,"5"]:
            std.get_result(choice)
        elif choice == "6":
            std.save_records()
            print("Goodbye!  Records Saved.")
            break
        else:
            print("Please choose a valid option(1-6).")
        
if __name__ =="__main__":
    main()