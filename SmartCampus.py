
import os
import csv
import json
import graphs

# Creating files automatically

for file in ["StudentDetails.csv", "Results.csv"]:
    if not os.path.exists(file):
        with open(file, "w", newline="") as f:
            pass

if not os.path.exists("Attendance.json"):
    with open("Attendance.json", "w") as f:
        json.dump([], f)


# ==============================
# A. STUDENT MANAGEMENT
# ==============================

def student_exists(sid):
    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == sid:
                return True
    return False


def add_student():
    sid = input("Enter Student ID: ")

    if student_exists(sid):
        print("Student already Exists")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    year = input("Enter Year: ")
    contact = input("Enter Contact Number: ")

    with open("StudentDetails.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([sid, name, dept, year, contact])

    print("Student added successfully")


def display_students():
    if os.path.getsize("StudentDetails.csv") == 0:
        print("No Student Details Found")
        return

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            print("ID:", i[0])
            print("Name:", i[1])
            print("Dept:", i[2])
            print("Year:", i[3])
            print("Contact:", i[4])
            print("--------------------")


def search_student():
    sid = input("Enter Student ID or Name: ")
    found = False

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == sid or i[1].lower() == sid.lower():
                print(i)
                found = True

    if found == False:
        print("Student not found")


def update_student():
    sid = input("Enter Student ID to update: ")
    data = []
    found = False

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == sid:
                found = True

                print("1. Update Name")
                print("2. Update Department")
                print("3. Update Year")
                print("4. Update Contact")

                ch = input("Enter choice: ")

                if ch == "1":
                    i[1] = input("Enter new Name: ")
                elif ch == "2":
                    i[2] = input("Enter new Department: ")
                elif ch == "3":
                    i[3] = input("Enter new Year: ")
                elif ch == "4":
                    i[4] = input("Enter new Contact: ")
                else:
                    print("Invalid choice")
                    return

            data.append(i)

    if found:
        with open("StudentDetails.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(data)

        print("Student details updated")
    else:
        print("Student not found")


def delete_student():
    sid = input("Enter Student ID to delete: ")
    data = []
    found = False

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == sid:
                found = True
            else:
                data.append(i)

    if found:
        with open("StudentDetails.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(data)

        print("Student deleted successfully")
    else:
        print("Student not found")


def department_details():
    dep = input("Enter Department: ")
    found = False

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[2]== dep:
                print(i)
                found = True

    if found == False:
        print("No students found in this department")


# ==============================
# B. ATTENDANCE MANAGEMENT
# ==============================

def record_attendance():
    sid = input("Enter Student ID: ")

    if student_exists(sid) == False:
        print("Student not found")
        return

    date = input("Enter Date (DD-MM-YYYY): ")
    status = input("Enter Present or Absent: ")

    if status.lower() != "present" and status.lower() != "absent":
        print("Invalid attendance status")
        return

    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    for i in attendance:
        if i["id"] == sid and i["date"] == date:
            print("Attendance already recorded for this date")
            return

    attendance.append({
        "id": sid,
        "date": date,
        "status": status.capitalize()
    })

    with open("Attendance.json", "w") as f:
        json.dump(attendance, f, indent=4)

    print("Attendance recorded successfully")


def attendance_percentage():
    sid = input("Enter Student ID: ")

    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    total = 0
    present = 0

    for i in attendance:
        if i["id"] == sid:
            total = total + 1

            if i["status"] == "Present":
                present = present + 1

    if total == 0:
        print("No attendance records found")
    else:
        percentage = (present / total) * 100
        print("Attendance Percentage:", percentage)


def below_75():
    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    with open("StudentDetails.csv", "r") as f:
        students = csv.reader(f)

        for s in students:
            total = 0
            present = 0

            for i in attendance:
                if i["id"] == s[0]:
                    total = total + 1

                    if i["status"] == "Present":
                        present = present + 1

            if total == 0:
                print(s[1], "- No attendance records")
            else:
                percentage = (present / total) * 100

                if percentage < 75:
                    print(s[1], "-", percentage, "%")


def attendance_history():
    sid = input("Enter Student ID: ")
    found = False

    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    for i in attendance:
        if i["id"] == sid:
            print("Date:", i["date"])
            print("Status:", i["status"])
            found = True

    if found == False:
        print("No attendance history found")


# ==============================
# C. ACADEMIC ANALYTICS
# ==============================

def enter_marks():
    sid = input("Enter Student ID: ")

    if student_exists(sid) == False:
        print("Student not found")
        return

    name = ""

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == sid:
                name = i[1]

    subject = input("Enter Subject: ")
    mark = float(input("Enter Marks: "))

    if mark < 0 or mark > 100:
        print("Enter marks between 0 and 100")
        return

    with open("Results.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([sid, name, subject, mark])

    print("Marks saved successfully")


def top_three():
    students = []

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            sid = i[0]
            name = i[1]
            mark = float(i[3])

            found = False

            for s in students:
                if s[0] == sid:
                    s[2] = s[2] + mark
                    s[3] = s[3] + 1
                    found = True

            if found == False:
                students.append([sid, name, mark, 1])

    for s in students:
        s.append(s[2] / s[3])

    # Sorting students according to average marks

    for i in range(len(students)):
        for j in range(i + 1, len(students)):
            if students[i][4] < students[j][4]:
                temp = students[i]
                students[i] = students[j]
                students[j] = temp

    print("Top 3 Students")

    for i in range(min(3, len(students))):
        print(students[i][1], "-", students[i][4])


def class_average():
    total = 0
    count = 0

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            total = total + float(i[3])
            count = count + 1

    if count == 0:
        print("No marks available")
    else:
        print("Class Average:", total / count)


def failed_students():
    found = False

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            if float(i[3]) < 40:
                print(i[1], "-", i[2], "-", i[3])
                found = True

    if found == False:
        print("No failed students")


def subject_performance():
    subject = input("Enter Subject: ")
    total = 0
    count = 0

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            if i[2].lower() == subject.lower():
                total = total + float(i[3])
                count = count + 1

    if count == 0:
        print("No records found")
    else:
        print("Subject Average:", total / count)


def low_performance_attendance():
    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    with open("StudentDetails.csv", "r") as f:
        students = csv.reader(f)

        for s in students:
            total = 0
            present = 0
            marks_total = 0
            marks_count = 0

            for i in attendance:
                if i["id"] == s[0]:
                    total = total + 1
                    if i["status"] == "Present":
                        present = present + 1

            with open("Results.csv", "r") as f2:
                reader = csv.reader(f2)

                for m in reader:
                    if m[0] == s[0]:
                        marks_total = marks_total + float(m[3])
                        marks_count = marks_count + 1

            if total > 0 and marks_count > 0:
                att = (present / total) * 100
                avg = marks_total / marks_count

                if att < 75 and avg < 40:
                    print(s[1], "- Attendance:", att,
                          "Average Marks:", avg)


def department_performance():
    dept = input("Enter Department: ")

    total = 0
    count = 0

    with open("StudentDetails.csv", "r") as f:
        students = csv.reader(f)

        for s in students:
            if s[2].lower() == dept.lower():

                with open("Results.csv", "r") as f2:
                    reader = csv.reader(f2)

                    for m in reader:
                        if m[0] == s[0]:
                            total = total + float(m[3])
                            count = count + 1

    if count == 0:
        print("No performance records found")
    else:
        print("Department Average:", total / count)


# ==============================
# D. REPORTS AND DATA MANAGEMENT
# ==============================

def load_records():
    with open("StudentDetails.csv", "r") as f:
        students = list(csv.reader(f))

    with open("Results.csv", "r") as f:
        results = list(csv.reader(f))

    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    print("Student Records Loaded:", len(students))
    print("Result Records Loaded:", len(results))
    print("Attendance Records Loaded:", len(attendance))


def generate_report():
    with open("StudentDetails.csv", "r") as f:
        students = list(csv.reader(f))

    with open("Results.csv", "r") as f:
        results = list(csv.reader(f))

    with open("Attendance.json", "r") as f:
        attendance = json.load(f)

    total_students = len(students)

    present = 0
    total = len(attendance)

    for i in attendance:
        if i["status"] == "Present":
            present = present + 1

    if total == 0:
        avg_attendance = 0
    else:
        avg_attendance = (present / total) * 100

    report = open("Report.txt", "w")

    report.write("SMART CAMPUS REPORT\n")
    report.write("--------------------\n")
    report.write("Total Students: " + str(total_students) + "\n")
    report.write("Average Attendance: " + str(avg_attendance) + "%\n")

    report.write("\nTOP PERFORMERS\n")

    student_marks = []

    for s in students:
        total_marks = 0
        count = 0

        for m in results:
            if m[0] == s[0]:
                total_marks = total_marks + float(m[3])
                count = count + 1

        if count > 0:
            student_marks.append([s[1], total_marks / count])

    for i in range(len(student_marks)):
        for j in range(i + 1, len(student_marks)):
            if student_marks[i][1] < student_marks[j][1]:
                temp = student_marks[i]
                student_marks[i] = student_marks[j]
                student_marks[j] = temp

    for i in range(min(3, len(student_marks))):
        report.write(student_marks[i][0] + " - " +
                     str(student_marks[i][1]) + "\n")

    report.write("\nSTUDENTS BELOW 75% ATTENDANCE\n")

    for s in students:
        total = 0
        present = 0

        for a in attendance:
            if a["id"] == s[0]:
                total = total + 1
                if a["status"] == "Present":
                    present = present + 1

        if total > 0:
            percentage = (present / total) * 100

            if percentage < 75:
                report.write(s[1] + " - " +
                             str(percentage) + "%\n")

    report.close()

    print("Report generated successfully")
    print("Check Report.txt")


# ==============================
# MAIN MENU
# ==============================

while True:

    print("\n========== SMART CAMPUS ==========")
    print("1. Student Management")
    print("2. Attendance Management")
    print("3. Academic Analytics")
    print("4. Reports and Data Management")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n--- STUDENT MANAGEMENT ---")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Department Details")

        ch = input("Enter choice: ")

        if ch == "1":
            add_student()
        elif ch == "2":
            display_students()
        elif ch == "3":
            search_student()
        elif ch == "4":
            update_student()
        elif ch == "5":
            delete_student()
        elif ch == "6":
            department_details()
        else:
            print("Invalid choice")

    elif choice == "2":

        print("\n--- ATTENDANCE MANAGEMENT ---")
        print("1. Record Attendance")
        print("2. Attendance Percentage")
        print("3. Students Below 75%")
        print("4. Attendance History")

        ch = input("Enter choice: ")

        if ch == "1":
            record_attendance()
        elif ch == "2":
            attendance_percentage()
        elif ch == "3":
            below_75()
        elif ch == "4":
            attendance_history()
        else:
            print("Invalid choice")

    elif choice == "3":

        print("\n--- ACADEMIC ANALYTICS ---")
        print("1. Enter Marks")
        print("2. Top 3 Students")
        print("3. Class Average")
        print("4. Failed Students")
        print("5. Subject Performance")
        print("6. Low Attendance and Performance")
        print("7. Department Performance")
        print("8. Subject-wise Graph")
        print("9. Top 3 Students Graph")
        print("10. Attendance Graph")
        print("11. Department Performance Graph")
        print("12. Back")   

        ch = input("Enter choice: ")

        if ch == "1":
            enter_marks()
        elif ch == "2":
            top_three()
        elif ch == "3":
            class_average()
        elif ch == "4":
            failed_students()
        elif ch == "5":
            subject_performance()
        elif ch == "6":
            low_performance_attendance()
        elif ch == "7":
            department_performance()
        elif ch == "8":
            graphs.subject_graph()
            print("Subject graph saved")

        elif ch == "9":
            graphs.top_students_graph()
            print("Top students graph saved")

        elif ch == "10":
            graphs.attendance_graph()
            print("Attendance graph saved")

        elif ch == "11":
            graphs.department_graph()
            print("Department graph saved")

        elif ch == "12":
            break

        else:
            print("Invalid choice. Try again.")

    elif choice == "4":

        print("\n--- REPORTS AND DATA MANAGEMENT ---")
        print("1. Student CSV Records")
        print("2. Attendance JSON Records")
        print("3. Examination CSV Records")
        print("4. Load Saved Records")
        print("5. Generate Text Report")

        ch = input("Enter choice: ")

        if ch == "1":
            display_students()
        elif ch == "2":
            with open("Attendance.json", "r") as f:
                print(json.dumps(json.load(f), indent=4))
        elif ch == "3":
            with open("Results.csv", "r") as f:
                reader = csv.reader(f)
                for i in reader:
                    print(i)
        elif ch == "4":
            load_records()
        elif ch == "5":
            generate_report()
        else:
            print("Invalid choice")

    elif choice == "5":
        print("Thank you for using SmartCampus!")
        break
   
input("Press Enter to exit...")
