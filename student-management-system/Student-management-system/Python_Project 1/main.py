from student import Student

from database import (
    load_students,
    add_student_to_database,
    find_student,
    update_student_in_database,
    delete_student_by_id,
    delete_all_students,
    get_class_statistics
)

from validators import (
    get_valid_name,
    get_valid_age,
    get_valid_marks,
    get_valid_attendance
)


# -------------------- LOAD STUDENTS --------------------

student_data = load_students()

student_objects = []

for data in student_data:
    student_objects.append(
        Student(
            data["id"],
            data["name"],
            data["age"],
            data["course"],
            data["marks"],
            data["attendance"]
        )
    )


# -------------------- STUDENT ID FUNCTION --------------------

def generate_student_id():
    if not student_objects:
        return "ST001"

    numbers = []

    for student in student_objects:
        try:
            number = int(student.id[2:])
            numbers.append(number)
        except ValueError:
            continue

    if not numbers:
        return "ST001"

    return f"ST{max(numbers) + 1:03d}"


# -------------------- ADD STUDENT --------------------

def add_student():
    student_id = generate_student_id()

    print("\nGenerated Student ID:", student_id)

    name = get_valid_name()
    age = get_valid_age()

    course = input(
        "Enter student course: "
    ).strip()

    marks = get_valid_marks()
    attendance = get_valid_attendance()

    student = Student(
        student_id,
        name,
        age,
        course,
        marks,
        attendance
    )

    add_student_to_database(
        student.to_dict()
    )

    student_objects.append(student)

    print("\nStudent added successfully!")
    print("Student ID:", student.id)
    print("Grade:", student.grade)


# -------------------- VIEW STUDENTS --------------------

def view_students():
    total_students = len(student_objects)

    if total_students == 0:
        print("\nNo students found.")
        return

    print("\n======================================")
    print("           STUDENT LIST")
    print("======================================")

    print(
        f"Total Students: {total_students}"
    )

    print(
        "======================================"
    )

    for student in student_objects:

        print(
            f"Student ID: {student.id}"
        )

        print(
            f"Name: {student.name}"
        )

        print(
            f"Age: {student.age}"
        )

        print(
            f"Course: {student.course}"
        )

        print(
            f"Marks: {student.marks}"
        )

        print(
            f"Attendance: {student.attendance}%"
        )

        print(
            f"Grade: {student.grade}"
        )

        print(
            "--------------------------------------"
        )


# -------------------- SEARCH STUDENT --------------------

def search_student():

    student_id = input(
        "Enter Student ID to search: "
    ).strip().upper()

    student = find_student(
        student_id
    )

    if student is None:
        print("\nStudent not found.")
        return

    print("\n======================================")
    print("           STUDENT FOUND")
    print("======================================")

    print(
        f"Student ID: {student['id']}"
    )

    print(
        f"Name: {student['name']}"
    )

    print(
        f"Age: {student['age']}"
    )

    print(
        f"Course: {student['course']}"
    )

    print(
        f"Marks: {student['marks']}"
    )

    print(
        f"Attendance: {student['attendance']}%"
    )

    print(
        f"Grade: {student['grade']}"
    )


# -------------------- STUDENT REPORT --------------------

def student_report():

    student_id = input(
        "Enter Student ID for report: "
    ).strip().upper()

    student = find_student(
        student_id
    )

    if student is None:
        print("\nStudent not found.")
        return

    print("\n======================================")
    print("           STUDENT REPORT")
    print("======================================")

    print(
        f"Student ID    : {student['id']}"
    )

    print(
        f"Name          : {student['name']}"
    )

    print(
        f"Age           : {student['age']}"
    )

    print(
        f"Course        : {student['course']}"
    )

    print(
        f"Marks         : {student['marks']}/100"
    )

    print(
        f"Grade         : {student['grade']}"
    )

    print(
        f"Attendance    : {student['attendance']}%"
    )

    if student["marks"] >= 50:
        print("Result        : PASS")
    else:
        print("Result        : FAIL")

    print(
        "======================================"
    )


# -------------------- CLASS STATISTICS --------------------

def class_statistics():

    statistics = get_class_statistics()

    total_students = (
        statistics["total_students"]
    )

    if total_students == 0:
        print("\nNo students found.")
        return

    print("\n======================================")
    print("          CLASS STATISTICS")
    print("======================================")

    print(
        f"Total Students       : "
        f"{total_students}"
    )

    print(
        f"Average Marks        : "
        f"{statistics['average_marks']:.2f}"
    )

    print(
        f"Highest Marks        : "
        f"{statistics['highest_marks']}"
    )

    print(
        f"Lowest Marks         : "
        f"{statistics['lowest_marks']}"
    )

    print(
        f"Average Attendance   : "
        f"{statistics['average_attendance']:.2f}%"
    )

    print(
        f"Passed Students      : "
        f"{statistics['passed_students']}"
    )

    print(
        f"Failed Students      : "
        f"{statistics['failed_students']}"
    )

    print(
        "======================================"
    )


# -------------------- UPDATE STUDENT --------------------

def update_student():

    student_id = input(
        "Enter Student ID to update: "
    ).strip().upper()

    existing_student = find_student(
        student_id
    )

    if existing_student is None:
        print("\nStudent not found.")
        return

    print("\n======================================")
    print("           STUDENT FOUND")
    print("======================================")

    print(
        f"Current Name: "
        f"{existing_student['name']}"
    )

    print(
        f"Current Age: "
        f"{existing_student['age']}"
    )

    print(
        f"Current Course: "
        f"{existing_student['course']}"
    )

    print(
        f"Current Marks: "
        f"{existing_student['marks']}"
    )

    print(
        f"Current Attendance: "
        f"{existing_student['attendance']}%"
    )

    print(
        f"Current Grade: "
        f"{existing_student['grade']}"
    )

    print("\nEnter new information:")

    new_name = get_valid_name()
    new_age = get_valid_age()

    new_course = input(
        "Enter new course: "
    ).strip()

    new_marks = get_valid_marks()
    new_attendance = get_valid_attendance()

    updated_student = Student(
        student_id,
        new_name,
        new_age,
        new_course,
        new_marks,
        new_attendance
    )

    success = update_student_in_database(
        updated_student.to_dict()
    )

    if success:

        for index, student in enumerate(
            student_objects
        ):

            if student.id == student_id:
                student_objects[index] = (
                    updated_student
                )
                break

        print(
            "\nStudent updated successfully!"
        )

        print(
            "New Grade:",
            updated_student.grade
        )

    else:

        print(
            "\nStudent could not be updated."
        )


# -------------------- DELETE STUDENT --------------------

def delete_student():

    print(
        "\n========== DELETE STUDENT =========="
    )

    print("1. Delete One Student")
    print("2. Delete All Students")
    print("3. Cancel")

    choice = input(
        "Enter your choice: "
    ).strip()

    # Delete one student
    if choice == "1":

        student_id = input(
            "Enter Student ID to delete: "
        ).strip().upper()

        student = find_student(
            student_id
        )

        if student is None:
            print("\nStudent not found.")
            return

        print("\nStudent found!")
        print(
            f"Name: {student['name']}"
        )

        print(
            f"Student ID: {student['id']}"
        )

        confirmation = input(
            "Are you sure you want to delete "
            "this student? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":

            success = delete_student_by_id(
                student_id
            )

            if success:

                student_objects[:] = [
                    student
                    for student in student_objects
                    if student.id != student_id
                ]

                print(
                    "\nStudent deleted successfully!"
                )

            else:

                print(
                    "\nStudent could not be deleted."
                )

        else:

            print(
                "\nDelete operation cancelled."
            )

    # Delete all students
    elif choice == "2":

        statistics = get_class_statistics()

        total_students = (
            statistics["total_students"]
        )

        if total_students == 0:

            print(
                "\nThere are no students to delete."
            )

            return

        print(
            f"\nTotal students: "
            f"{total_students}"
        )

        confirmation = input(
            "WARNING: This will delete ALL "
            f"{total_students} students.\n"
            "Are you sure? Type 'yes' to continue: "
        ).strip().lower()

        if confirmation == "yes":

            deleted_count = (
                delete_all_students()
            )

            student_objects.clear()

            print(
                f"\nAll {deleted_count} students "
                "have been deleted successfully!"
            )

        else:

            print(
                "\nDelete operation cancelled."
            )

    # Cancel
    elif choice == "3":

        print(
            "\nDelete operation cancelled."
        )

    else:

        print("\nInvalid choice.")


# -------------------- MAIN MENU --------------------

while True:

    print(
        "\n======================================"
    )

    print(
        "       STUDENT MANAGEMENT SYSTEM"
    )

    print(
        "======================================"
    )

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Student Report")
    print("5. Class Statistics")
    print("6. Update Student")
    print("7. Delete Student")
    print("8. Exit")

    choice = input(
        "\nEnter your choice: "
    ).strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        student_report()

    elif choice == "5":
        class_statistics()

    elif choice == "6":
        update_student()

    elif choice == "7":
        delete_student()

    elif choice == "8":

        print(
            "\nThank you for using "
            "Student Management System!"
        )

        break

    else:

        print(
            "\nInvalid choice. "
            "Please enter a number from 1 to 8."
        )