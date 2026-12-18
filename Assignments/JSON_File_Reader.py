import json

def main():
    try:
        with open("students.json") as file:
            data = json.load(file)

            print("Student Details".center(30, '-'))
            print()
            for row in data["Students"]:
                
                print(f"Roll Number: {row['Roll_Number']}\nName: {row['Name']}\nMarks: {row['Marks']}")
                print("-" * 30)
    except FileNotFoundError:
        print("File doesn't exist.")

    except json.JSONDecodeError:
        print("JSON Parsing Error.")

if __name__ == "__main__":
    main()