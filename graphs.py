import matplotlib.pyplot as plt
import csv
import json

def subject_graph():
    subjects = []
    totals = []
    counts = []

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            subject = i[1]
            score = float(i[3])

            if subject not in subjects:
                subjects.append(subject)
                totals.append(score)
                counts.append(1)
            else:
                pos = subjects.index(subject)
                totals[pos] += score
                counts[pos] += 1

    averages = []

    for i in range(len(subjects)):
        averages.append(totals[i] / counts[i])

    plt.bar(subjects, averages)
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.title("Subject-wise Performance")
    plt.ylim(0, 100)
    plt.savefig("subject_graph.png")
    plt.close()



def top_students_graph():
    names = []
    totals = []
    counts = []

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            name = i[1]
            score = float(i[2])

            if name not in names:
                names.append(name)
                totals.append(score)
                counts.append(1)
            else:
                pos = names.index(name)
                totals[pos] += score
                counts[pos] += 1

    averages = []

    for i in range(len(names)):
        averages.append(totals[i] / counts[i])

    for i in range(len(averages)):
        for j in range(i + 1, len(averages)):
            if averages[i] < averages[j]:
                averages[i], averages[j] = averages[j], averages[i]
                names[i], names[j] = names[j], names[i]

    plt.bar(names[:3], averages[:3])
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.title("Top 3 Students")
    plt.ylim(0, 100)
    plt.savefig("top_students.png")
    plt.close()




def attendance_graph():
    present = 0
    absent = 0

    with open("Attendance.json", "r") as f:
        data = json.load(f)

    for i in data:
        if i["Status"] == "Present":
            present += 1
        else:
            absent += 1

    if present + absent == 0:
        print("No attendance records")
        return

    plt.pie(
        [present, absent],
        labels=["Present", "Absent"],
        autopct="%1.1f%%"
    )

    plt.title("Attendance Analysis")
    plt.savefig("attendance_graph.png")
    plt.close()



def department_graph():
    departments = []
    totals = []
    counts = []

    students = {}

    with open("StudentDetails.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            students[i[0]] = i[2]

    with open("Results.csv", "r") as f:
        reader = csv.reader(f)

        for i in reader:
            sid = i[0]
            score = float(i[2])

            if sid in students:
                dept = students[sid]

                if dept not in departments:
                    departments.append(dept)
                    totals.append(score)
                    counts.append(1)
                else:
                    pos = departments.index(dept)
                    totals[pos] += score
                    counts[pos] += 1

    averages = []

    for i in range(len(departments)):
        averages.append(totals[i] / counts[i])

    plt.bar(departments, averages)
    plt.xlabel("Departments")
    plt.ylabel("Average Marks")
    plt.title("Department-wise Performance")
    plt.ylim(0, 100)
    plt.savefig("department_graph.png")
    plt.close()
