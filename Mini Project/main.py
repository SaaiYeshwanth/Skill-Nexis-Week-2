import csv
import os

filename = "student.csv"
fields = ["Name", "Marks", "Roll_Number"]

def addStudent():
    with open(filename, "a") as file:
        row = {}
        row["Name"] = input("Enter you Name: ")
        row["Marks"] = round(float(input("Enter your Marks: ")), 2)
        row["Roll_Number"] = input("Enter your Roll Number: ")

        if not searchStudent(row["Roll_Number"]):
            csvwriter = csv.DictWriter(file, fieldnames = fields)
            csvwriter.writerow(row)
            return True
    return False

def searchStudent(roll):
    with open(filename) as file:
        csvreader = csv.DictReader(file)

        for row in csvreader:
            if row["Roll_Number"] == roll:
                return row
        return False

def viewStudent():
    with open(filename) as file:
        csvreader = csv.DictReader(file)

        for row in csvreader:
            print(f"Name: {row['Name']}, Marks: {row['Marks']}, Roll Number: {row['Roll_Number']}")

def deleteStudent():
    roll = input("Enter the Roll Number to be deleted: ")

    if searchStudent(roll):
        with (open (filename) as file1,
            open ("temp.csv", "w") as file2):
            csvreader = csv.DictReader(file1)
            csvwriter = csv.DictWriter(file2, fieldnames = fields)
            csvwriter.writeheader()

            for row in csvreader:
                if row["Roll_Number"] != roll:
                    csvwriter.writerow(row)
        os.replace("temp.csv", filename)
        return True

    else:
        print("Roll Number doesn't exist.")        

def main():
    if not os.path.exists(filename):
        with open(filename, "w") as file:

            csvwriter = csv.DictWriter(file, fieldnames = fields)

            csvwriter.writeheader()

    print("-----STUDENT MANAGEMENT SYSTEM-----")
    while True:
        print("1.Add Student details\n2.Search Student details\n3.View Student details\n4.Delete Student\n5.Exit")
        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                if addStudent():
                    print("Student details added successfully.")
                else:
                    print("Error while adding Student details.")
                    print("Try again.")

            case 2:
                roll = input("Enter the Roll Number to be searched: ")
                value = searchStudent(roll)
                if value:
                    print("Student details found.")
                    print(f"Name: {value['Name']}, Marks: {value['Marks']}, Roll Number: {value['Roll_Number']}")
                else:
                    print("Student not found.")

            case 3:
                viewStudent()

            case 4:
                if deleteStudent():
                    print("Deleted successfully.")

            case 5:
                print("Exiting...")
                break

            case _:
                print("Invalid choice.")
                print("Try again.")

if __name__ == "__main__":
    main()