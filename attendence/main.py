from datetime import datetime
import os

if not os.path.exists("students.txt"):
    with open("students.txt", "w") as f:
        f.write("RegNo|Name\n")

if not os.path.exists("attendance.txt"):
    with open("attendance.txt", "w") as f:
        f.write("Date|AbsentRegNos\n")

def load_students():
    students = {}
    with open("students.txt", "r") as f:
        for line in f:
            data = line.strip().split("|")
            if len(data) == 2 and data[0] != "RegNo":
                students[data[0]] = data[1]
    return students

def load_attendance():
    records = {}
    with open("attendance.txt", "r") as f:
        for line in f:
            data = line.strip().split("|")
            if len(data) == 2 and data[0] != "Date":
                records[data[0]] = data[1]
    return records

def add_students():
    students = load_students()

    n = input("Enter number of students to add: ")

    if not n.isdigit() or int(n) <= 0:
        print("Invalid number")
        return

    with open("students.txt", "a") as f:
        for i in range(int(n)):
            print("\nStudent", i + 1)

            regno = input("Enter register number: ").strip()
            name = input("Enter student name: ").strip()

            if not regno or not name or "|" in regno or "|" in name or regno in students:
                print("Invalid or duplicate details")
                continue

            f.write(regno + "|" + name + "\n")
            students[regno] = name

    print("Student details saved!")

def save_attendance(records):
    with open("attendance.txt", "w") as f:
        f.write("Date|AbsentRegNos\n")
        for date, absent in records.items():
            f.write(date + "|" + absent + "\n")

def mark_attendance():
    students = load_students()
    records = load_attendance()

    if not students:
        print("First add student details")
        return

    date = input("Enter date (DD-MM-YYYY): ")

    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        print("Invalid date")
        return

    if date in records:
        choice = input("Date already exists. Edit? (yes/no): ")
        if choice.lower() != "yes":
            return

    print("\nStudent List:")
    for regno, name in students.items():
        print(regno, "-", name)

    value = input("Enter absent register numbers (comma separated, - if none): ")

    absent = list(dict.fromkeys(
        x.strip() for x in value.split(",") if x.strip()
    ))

    if "-" in absent and len(absent) > 1:
        print("Invalid input")
        return

    if absent == ["-"]:
        absent = []

    if any(x not in students for x in absent):
        print("Invalid register number")
        return

    records[date] = ",".join(absent) if absent else "-"
    save_attendance(records)

    print("Saved!")
    print("Present:", len(students) - len(absent), "of", len(students))



def student_report():
    students = load_students()
    records = load_attendance()

    regno = input("Enter register number: ")

    if regno not in students:
        print("Student not found")
        return

    held = len(records)
    attended = sum(
        absent == "-" or regno not in absent.split(",")
        for absent in records.values()
    )

    percentage = attended / held * 100 if held else 0

    print("\nStudent:", students[regno])
    print("Classes Attended:", attended)
    print("Classes Held:", held)
    print("Percentage:", round(percentage, 2), "%")

    if held and percentage < 75:
        needed = max(0, 3 * held - 4 * attended)
        print("Needs", needed, "more classes in a row")

def below_75():
    students = load_students()
    records = load_attendance()
    held = len(records)

    if held == 0:
        print("No attendance records")
        return

    found = False

    for regno, name in students.items():
        attended = sum(
            absent == "-" or regno not in absent.split(",")
            for absent in records.values()
        )

        percentage = attended / held * 100

        if percentage < 75:
            needed = max(0, 3 * held - 4 * attended)
            print(name, attended, "/", held,
                  "=", round(percentage, 2), "%",
                  "Needs", needed, "classes in a row")
            found = True

    if not found:
        print("No students below 75%")

def daily_report():
    students = load_students()
    records = load_attendance()

    date = input("Enter date (DD-MM-YYYY): ")

    if date not in records:
        print("Date not found")
        return

    absent = records[date].split(",") if records[date] != "-" else []

    print("Students Present:",
          len(students) - len(absent), "of", len(students))

def monthly_report():
    students = load_students()
    records = load_attendance()

    regno = input("Enter register number: ")

    if regno not in students:
        print("Student not found")
        return

    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month")
        return

    selected = {}

    for date, absent in records.items():
        if datetime.strptime(date, "%d-%m-%Y").strftime("%Y-%m") == month:
            selected[date] = absent

    held = len(selected)

    attended = sum(
        absent == "-" or regno not in absent.split(",")
        for absent in selected.values()
    )

    percentage = attended / held * 100 if held else 0

    print("\nMonthly Attendance Report")
    print("Student:", students[regno])
    print("Classes Attended:", attended)
    print("Classes Held:", held)
    print("Percentage:", round(percentage, 2), "%")

def update_student():
    students = load_students()
    regno = input("Enter register number: ")

    if regno not in students:
        print("Student not found")
        return

    new_name = input("Enter new name: ")

    students[regno] = new_name

    with open("students.txt", "w") as f:
        f.write("RegNo|Name\n")
        for r, n in students.items():
            f.write(r + "|" + n + "\n")

    print("Student updated!")


def delete_student():
    students = load_students()
    regno = input("Enter register number: ")

    if regno not in students:
        print("Student not found")
        return

    del students[regno]

    with open("students.txt", "w") as f:
        f.write("RegNo|Name\n")
        for r, n in students.items():
            f.write(r + "|" + n + "\n")

    print("Student deleted")

while True:
    print("\nATTENDANCE REGISTER")
    print("1. Add Students")
    print("2. Mark Attendance")
    print("3. Student Report")
    print("4. Students Below 75%")
    print("5. Daily Present Count")
    print("6. Monthly Report")
    print("7. Update Student")
    print("8. Delete Student")
    print("9. Exit")


    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_students()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        student_report()
    elif choice == "4":
        below_75()
    elif choice == "5":
        daily_report()
    elif choice == "6":
        monthly_report()
    elif choice == "7":
        update_student()
    elif choice == "8":
        delete_student()
    elif choice == "9":
        print("Program closed")
        break
    else:
        print("Invalid choice")

    
