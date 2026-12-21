
students = []
attendance = []
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    return False
def is_valid_date(date):
    parts = date.split("-")
    if len(parts) != 3:
        return False
    if not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        return False
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    if year < 1 or month < 1 or month > 12:
        return False
    days = [31, 29 if is_leap_year(year) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return 1 <= day <= days[month - 1]
def date_to_number(date):
    day, month, year = map(int, date.split("-"))
    total = 365 * (year - 1)
    total += (year - 1) // 4
    total -= (year - 1) // 100
    total += (year - 1) // 400
    for m in range(1, month):
        days = [31, 29 if is_leap_year(year) else 28,
                31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        total += days[m - 1]
    return total + day
def days_between(date1, date2):
    return abs(date_to_number(date1) - date_to_number(date2))
def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 2:
                    students.append({
                        "regno": parts[0],
                        "name": parts[1]
                    })
    except FileNotFoundError:
        pass
def load_attendance():
    try:
        with open("attendance.txt", "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 2:
                    absent = [] if parts[1] == "-" else parts[1].split(",")
                    attendance.append({
                        "date": parts[0],
                        "absent": absent
                    })
    except FileNotFoundError:
        pass
def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(student["regno"] + "|" +
                       student["name"] + "\n")
def save_attendance():
    with open("attendance.txt", "w") as file:
        for record in attendance:
            absent = ",".join(record["absent"])
            if absent == "":
                absent = "-"
            file.write(record["date"] + "|" + absent + "\n")
def add_student():
    regno = input("Enter register number: ").strip()
    name = input("Enter student name: ").strip()
    if "|" in regno or "|" in name or not regno or not name:
        print("Invalid input")
        return
    for student in students:
        if student["regno"] == regno:
            print("Register number already exists")
            return
    students.append({"regno": regno, "name": name})
    save_students()
    print("Student added successfully.")
def get_absent_students():
    print("\nAll students are PRESENT by default.")
    value = input("Enter absent register numbers (comma separated, - if none): ")
    if value.strip() in ["", "-"]:
        return []
    absent = [x.strip() for x in value.split(",")]
    valid_regnos = [s["regno"] for s in students]
    for regno in absent:
        if regno not in valid_regnos:
            print("Invalid register number:", regno)
            return None
    return list(set(absent))
def mark_attendance():
    date = input("Enter date (DD-MM-YYYY): ")
    if not is_valid_date(date):
        print("Invalid date.")
        return
    for record in attendance:
        if record["date"] == date:
            print("Attendance already marked for this date")
            choice = input("Do you want to edit? (yes/no): ").lower()
            if choice == "yes":
                absent = get_absent_students()
                if absent is not None:
                    record["absent"] = absent
                    save_attendance()
                    print("Attendance updated successfully.")
            return
    absent = get_absent_students()
    if absent is None:
        return
    attendance.append({"date": date, "absent": absent})
    save_attendance()
    present = len(students) - len(absent)
    print("Attendance saved successfully.")
    print("Present:", present, "out of", len(students))
def student_report():
    regno = input("Enter register number: ")
    found = False
    attended = 0
    held = 0
    for student in students:
        if student["regno"] == regno:
            found = True
            name = student["name"]
            break
    if not found:
        print("Student not found")
        return
    for record in attendance:
        held += 1
        if regno not in record["absent"]:
            attended += 1
    if held == 0:
        print("No attendance records available")
        return
    percentage = (attended / held) * 100
    print("\nStudent Name:", name)
    print("Register Number:", regno)
    print("Classes Attended:", attended)
    print("Classes Held:", held)
    print("Attendance Percentage:", round(percentage, 2), "%")
def below_75():
    print("\nStudents Below 75%:")
    for student in students:
        attended = 0
        held = 0
        for record in attendance:
            held += 1
            if student["regno"] not in record["absent"]:
                attended += 1
        if held > 0:
            percentage = (attended / held) * 100
            if percentage < 75:
                needed = 3 * held - 4 * attended
                print(student["name"], "|",
                      attended, "/", held, "|",
                      round(percentage, 2), "%")
                print("Needs", needed,
                      "more classes toreach 75%.")
def daily_report():
    if len(attendance) == 0:
        print("No attendance records.")
        return
    print("\nDate\t\tPresent Students")
    for record in attendance:
        present = len(students) - len(record["absent"])
        print(record["date"], "\t", present)
def monthly_report():
    regno = input("Enter register number: ")
    month = input("Enter month (YYYY-MM): ")
    if len(month) != 7 or month[4] != "-":
        print("Invalid month")
        return
    if not month[:4].isdigit() or not month[5:].isdigit():
        print("Invalid month")
        return
    if int(month[4:]) < 1 or int(month[4:]) > 12:
        print("Invalid month")
        return
    attended = 0
    held = 0
    for record in attendance:
        date = record["date"]
        if date[6:10] + "-" + date[3:5] == month:
            held += 1
            if regno not in record["absent"]:
                attended += 1
                print(date, "- Present")
            else:
                print(date, "- Absent")
    if held == 0:
        print("No records for this month.")
        return
    percentage = (attended / held) * 100
    print("\nMonthly Attendance Report")
    print("Classes Attended:", attended)
    print("Classes Held:", held)
    print("Percentage:", round(percentage, 2), "%")
def main():
    load_students()
    load_attendance()
    print("ATTENDANCE REGISTER")
    print("Enter today's date")
    today = input("Today's date (DD-MM-YYYY): ")
    while not is_valid_date(today):
        print("Invalid date")
        today = input("Today's date (DD-MM-YYYY): ")
    while True:
        print("\nATTENDANCE MENU")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. Student Attendance Report")
        print("4. Students Below 75%")
        print("5. Daily Present Count")
        print("6. Monthly Report")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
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
            print("Attendance Register Closed.")
            break
        else:
            print("Invalid choice")
main()
