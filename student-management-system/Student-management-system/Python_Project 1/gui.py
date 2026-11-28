import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

from student import Student

from database import (
    add_student_to_database,
    load_students,
    find_student,
    update_student_in_database,
    delete_student_by_id,
    delete_all_students,
    add_exam_record,
    get_exam_records,
    delete_exam_record,
    generate_application_number,
    generate_roll_number
)


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("Student Management System")
root.geometry("850x650")
root.resizable(False, False)


# ============================================================
# STUDENT ID
# ============================================================

def generate_student_id():
    students = load_students()

    if not students:
        return "ST001"

    numbers = []

    for student in students:
        try:
            number = int(student["id"][2:])
            numbers.append(number)
        except (ValueError, KeyError):
            continue

    if not numbers:
        return "ST001"

    return f"ST{max(numbers) + 1:03d}"


# ============================================================
# PRINT REPORT
# ============================================================

def print_report(title, content):

    filename = "student_report.txt"

    try:
        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:
            file.write(title)
            file.write("\n\n")
            file.write(content)

        os.startfile(
            os.path.abspath(filename),
            "print"
        )

        messagebox.showinfo(
            "Print",
            "The report has been sent to the default printer."
        )

    except AttributeError:

        messagebox.showinfo(
            "Print",
            f"Report saved as:\n{filename}"
        )

    except Exception as error:

        messagebox.showerror(
            "Print Error",
            str(error)
        )


# ============================================================
# PERSONAL REPORT
# ============================================================

def create_personal_report(student):

    academic_year = (
        (student["current_semester"] + 1) // 2
    )

    return (
        "============================================\n"
        "             STUDENT PERSONAL REPORT\n"
        "============================================\n\n"

        f"Application Number : {student['application_number']}\n"
        f"Roll Number        : {student['roll_number']}\n"
        f"Student ID         : {student['id']}\n\n"

        f"Student Name       : {student['name']}\n"
        f"Date of Birth      : {student['dob']}\n"
        f"Age                : {student['age']}\n"
        f"Gender             : {student['gender']}\n"
        f"Caste              : {student['caste']}\n\n"

        "--------------- FAMILY DETAILS ---------------\n"

        f"Father's Name      : {student['father_name']}\n"
        f"Father's Phone     : {student['father_phone']}\n"
        f"Father's Email     : {student['father_email']}\n\n"

        f"Mother's Name      : {student['mother_name']}\n"
        f"Mother's Phone     : {student['mother_phone']}\n"
        f"Mother's Email     : {student['mother_email']}\n\n"

        "--------------- STUDENT CONTACT ---------------\n"

        f"Student Phone      : {student['student_phone']}\n"
        f"Student Email      : {student['student_email']}\n\n"

        "--------------- COURSE DETAILS ---------------\n"

        f"Course             : {student['course']}\n"
        f"Joining Year       : {student['joining_year']}\n"
        f"Course Duration    : "
        f"{student['course_duration_years']} years\n"
        f"Current Semester   : "
        f"{student['current_semester']}\n"
        f"Academic Year      : {academic_year}\n"

        "\n============================================\n"
    )


# ============================================================
# EXAMINATION REPORT
# ============================================================

def create_exam_report(student, exams):

    lines = []

    lines.append(
        "============================================"
    )

    lines.append(
        "          STUDENT EXAMINATION REPORT"
    )

    lines.append(
        "============================================"
    )

    lines.append("")

    lines.append(
        f"Student Name       : {student['name']}"
    )

    lines.append(
        f"Student ID         : {student['id']}"
    )

    lines.append(
        f"Roll Number        : {student['roll_number']}"
    )

    lines.append(
        f"Course             : {student['course']}"
    )

    lines.append("")

    if not exams:

        lines.append(
            "No examination records found."
        )

    else:

        for exam in exams:

            lines.append(
                "--------------------------------------------"
            )

            lines.append(
                f"Semester           : {exam['semester']}"
            )

            lines.append(
                f"Subject            : {exam['subject']}"
            )

            lines.append(
                f"Exam               : {exam['exam_name']}"
            )

            lines.append(
                f"Marks              : "
                f"{exam['marks_obtained']}/"
                f"{exam['maximum_marks']}"
            )

            lines.append(
                f"Grade              : {exam['grade']}"
            )

            lines.append(
                f"Result             : {exam['result']}"
            )

    lines.append(
        "\n============================================"
    )

    return "\n".join(lines)


# ============================================================
# COMPLETE REPORT
# ============================================================

def create_complete_report(student, exams):

    personal = create_personal_report(student)

    examination = create_exam_report(
        student,
        exams
    )

    return personal + "\n\n" + examination


# ============================================================
# ADD STUDENT
# ============================================================

def add_student():

    window = tk.Toplevel(root)

    window.title(
        "Add Student Personal Details"
    )

    window.geometry(
        "650x750"
    )

    window.resizable(
        False,
        True
    )

    # --------------------------------------------------------
    # MAIN CANVAS
    # --------------------------------------------------------

    canvas = tk.Canvas(
        window,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        window,
        orient=tk.VERTICAL,
        command=canvas.yview
    )

    form = tk.Frame(canvas)

    # Update scroll region whenever form size changes
    form.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    # Put form inside canvas
    canvas_window = canvas.create_window(
        (0, 0),
        window=form,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    # Make form width match the canvas
    def update_form_width(event):
        canvas.itemconfig(
            canvas_window,
            width=event.width
        )

    canvas.bind(
        "<Configure>",
        update_form_width
    )

    canvas.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    scrollbar.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    # --------------------------------------------------------
    # MOUSE WHEEL SCROLLING
    # --------------------------------------------------------

    def on_mousewheel(event):
        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # Bind mouse wheel when pointer is over the window
    canvas.bind(
        "<Enter>",
        lambda event: canvas.bind_all(
            "<MouseWheel>",
            on_mousewheel
        )
    )

    canvas.bind(
        "<Leave>",
        lambda event: canvas.unbind_all(
            "<MouseWheel>"
        )
    )

    # --------------------------------------------------------
    # FORM TITLE
    # --------------------------------------------------------

    tk.Label(
        form,
        text="STUDENT PERSONAL DETAILS",
        font=("Arial", 18, "bold")
    ).pack(
        pady=20
    )

    fields = {}

    field_names = [
        "Student Name",
        "Age",
        "Date of Birth (DOB)",
        "Father's Name",
        "Mother's Name",
        "Father Phone Number",
        "Father Email Id",
        "Mother Phone Number",
        "Mother Email Id",
        "Student Phone Number",
        "Student Email Id",
        "Caste",
        "Course",
        "Joining Year",
        "Course Duration (Years)",
        "Current Semester"
    ]

    for field in field_names:

        tk.Label(
            form,
            text=field + ":"
        ).pack()

        entry = tk.Entry(
            form,
            width=45
        )

        entry.pack(
            pady=4
        )

        fields[field] = entry

    # --------------------------------------------------------
    # GENDER
    # --------------------------------------------------------

    tk.Label(
        form,
        text="Gender:"
    ).pack()

    gender_var = tk.StringVar(
        value="Male"
    )

    gender_box = ttk.Combobox(
        form,
        textvariable=gender_var,
        values=[
            "Male",
            "Female",
            "Other"
        ],
        state="readonly",
        width=42
    )

    gender_box.pack(
        pady=4
    )

    # --------------------------------------------------------
    # SAVE STUDENT
    # --------------------------------------------------------

    def save_student():

        values = {
            key: entry.get().strip()
            for key, entry in fields.items()
        }

        # Name
        if not values["Student Name"]:

            messagebox.showerror(
                "Invalid Input",
                "Student name is required.",
                parent=window
            )

            return

        # Course
        if not values["Course"]:

            messagebox.showerror(
                "Invalid Input",
                "Student course is required.",
                parent=window
            )

            return

        # Age
        try:

            age = int(
                values["Age"]
            )

            if age <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Enter a valid age.",
                parent=window
            )

            return

        # Joining year
        try:

            joining_year = int(
                values["Joining Year"]
            )

            if joining_year < 2000:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Enter a valid joining year.",
                parent=window
            )

            return

        # Course duration
        try:

            duration = int(
                values["Course Duration (Years)"]
            )

            if duration <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Course duration must be greater than 0.",
                parent=window
            )

            return

        # Current semester
        try:

            semester = int(
                values["Current Semester"]
            )

            maximum_semester = duration * 2

            if not 1 <= semester <= maximum_semester:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Semester",
                f"Enter a semester between 1 and "
                f"{duration * 2}.",
                parent=window
            )

            return

        # Automatic numbers
        student_id = generate_student_id()

        application_number = (
            generate_application_number(
                joining_year
            )
        )

        roll_number = (
            generate_roll_number(
                joining_year
            )
        )

        # Create Student object
        student = Student(
            student_id,
            values["Student Name"],
            age,
            values["Date of Birth (DOB)"],
            values["Father's Name"],
            values["Mother's Name"],
            values["Father Phone Number"],
            values["Father Email Id"],
            values["Mother Phone Number"],
            values["Mother Email Id"],
            values["Student Phone Number"],
            values["Student Email Id"],
            gender_var.get(),
            values["Caste"],
            values["Course"],
            application_number,
            roll_number,
            joining_year,
            duration,
            semester
        )

        try:

            add_student_to_database(
                student.to_dict()
            )

            academic_year = (
                (semester + 1) // 2
            )

            messagebox.showinfo(
                "Success",
                f"Student added successfully!\n\n"
                f"Student ID: {student_id}\n"
                f"Application No.: {application_number}\n"
                f"Roll No.: {roll_number}\n"
                f"Academic Year: {academic_year}",
                parent=window
            )

            window.destroy()

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=window
            )

    # --------------------------------------------------------
    # SAVE BUTTON
    # --------------------------------------------------------

    tk.Button(
        form,
        text="Save Student Details",
        width=25,
        height=2,
        command=save_student
    ).pack(
        pady=25
    )

    # Start at the top
    canvas.yview_moveto(0)


# ============================================================
# ADD EXAMINATION
# ============================================================

def add_examination():

    window = tk.Toplevel(root)

    window.title(
        "Add Examination Record"
    )

    window.geometry(
        "500x650"
    )

    tk.Label(
        window,
        text="ADD EXAMINATION RECORD",
        font=("Arial", 18, "bold")
    ).pack(
        pady=20
    )

    fields = {}

    names = [
        "Student ID",
        "Semester",
        "Subject",
        "Exam Name",
        "Marks Obtained",
        "Maximum Marks"
    ]

    for field in names:

        tk.Label(
            window,
            text=field + ":"
        ).pack()

        entry = tk.Entry(
            window,
            width=35
        )

        entry.pack(
            pady=5
        )

        fields[field] = entry

    def save_exam():

        student_id = (
            fields["Student ID"]
            .get()
            .strip()
            .upper()
        )

        student = find_student(
            student_id
        )

        if student is None:

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )

            return

        try:

            semester = int(
                fields["Semester"]
                .get()
                .strip()
            )

            maximum_semester = (
                student["course_duration_years"] * 2
            )

            if not 1 <= semester <= maximum_semester:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Semester",
                "Enter a valid semester.",
                parent=window
            )

            return

        subject = (
            fields["Subject"]
            .get()
            .strip()
        )

        exam_name = (
            fields["Exam Name"]
            .get()
            .strip()
        )

        try:

            marks = float(
                fields["Marks Obtained"]
                .get()
                .strip()
            )

            maximum = float(
                fields["Maximum Marks"]
                .get()
                .strip()
            )

            if (
                marks < 0
                or maximum <= 0
                or marks > maximum
            ):
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Marks",
                "Check marks obtained and maximum marks.",
                parent=window
            )

            return

        if not subject:

            messagebox.showerror(
                "Invalid Input",
                "Subject is required.",
                parent=window
            )

            return

        try:

            add_exam_record(
                student_id,
                semester,
                subject,
                exam_name,
                marks,
                maximum
            )

            messagebox.showinfo(
                "Success",
                "Examination record added.",
                parent=window
            )

            window.destroy()

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=window
            )

    tk.Button(
        window,
        text="Save Examination Record",
        width=25,
        height=2,
        command=save_exam
    ).pack(
        pady=25
    )


# ============================================================
# VIEW STUDENTS
# ============================================================

def view_students():

    students = load_students()

    window = tk.Toplevel(root)

    window.title(
        "View Students"
    )

    window.geometry(
        "1400x650"
    )

    columns = (
        "id",
        "application",
        "roll",
        "name",
        "dob",
        "gender",
        "course",
        "semester"
    )

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings"
    )

    headings = {
        "id": "Student ID",
        "application": "Application No.",
        "roll": "Roll No.",
        "name": "Name",
        "dob": "DOB",
        "gender": "Gender",
        "course": "Course",
        "semester": "Semester"
    }

    for column in columns:

        table.heading(
            column,
            text=headings[column]
        )

        table.column(
            column,
            width=150
        )

    for student in students:

        table.insert(
            "",
            tk.END,
            values=(
                student["id"],
                student["application_number"],
                student["roll_number"],
                student["name"],
                student["dob"],
                student["gender"],
                student["course"],
                student["current_semester"]
            )
        )

    table.pack(
        fill=tk.BOTH,
        expand=True,
        padx=10,
        pady=10
    )


# ============================================================
# REPORTS
# ============================================================

def reports():

    window = tk.Toplevel(root)

    window.title(
        "Student Reports"
    )

    window.geometry(
        "1100x750"
    )

    tk.Label(
        window,
        text="STUDENT REPORTS",
        font=("Arial", 20, "bold")
    ).pack(
        pady=15
    )

    control = tk.Frame(window)
    control.pack(
        pady=10
    )

    tk.Label(
        control,
        text="Student ID:"
    ).grid(
        row=0,
        column=0,
        padx=5
    )

    id_entry = tk.Entry(
        control,
        width=20
    )

    id_entry.grid(
        row=0,
        column=1,
        padx=5
    )

    report_text = tk.Text(
        window,
        width=130,
        height=35,
        font=("Courier New", 10)
    )

    report_text.pack(
        fill=tk.BOTH,
        expand=True,
        padx=10,
        pady=10
    )

    def get_student():

        student_id = (
            id_entry.get()
            .strip()
            .upper()
        )

        return find_student(
            student_id
        )

    def show_personal():

        student = get_student()

        if student is None:

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )

            return

        report_text.delete(
            "1.0",
            tk.END
        )

        report_text.insert(
            tk.END,
            create_personal_report(
                student
            )
        )

    def show_examination():

        student = get_student()

        if student is None:

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )

            return

        exams = get_exam_records(
            student["id"]
        )

        report_text.delete(
            "1.0",
            tk.END
        )

        report_text.insert(
            tk.END,
            create_exam_report(
                student,
                exams
            )
        )

    def show_complete():

        student = get_student()

        if student is None:

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )

            return

        exams = get_exam_records(
            student["id"]
        )

        report_text.delete(
            "1.0",
            tk.END
        )

        report_text.insert(
            tk.END,
            create_complete_report(
                student,
                exams
            )
        )

    def print_personal():

        student = get_student()

        if student is None:
            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )
            return

        print_report(
            "Student Personal Report",
            create_personal_report(
                student
            )
        )

    def print_examination():

        student = get_student()

        if student is None:
            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )
            return

        exams = get_exam_records(
            student["id"]
        )

        print_report(
            "Student Examination Report",
            create_exam_report(
                student,
                exams
            )
        )

    def print_complete():

        student = get_student()

        if student is None:
            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )
            return

        exams = get_exam_records(
            student["id"]
        )

        print_report(
            "Complete Student Report",
            create_complete_report(
                student,
                exams
            )
        )

    buttons = [
        (
            "Personal Report",
            show_personal
        ),
        (
            "Examination Report",
            show_examination
        ),
        (
            "Complete Report",
            show_complete
        ),
        (
            "Print Personal",
            print_personal
        ),
        (
            "Print Examination",
            print_examination
        ),
        (
            "Print Complete",
            print_complete
        )
    ]

    for index, (
        text,
        command
    ) in enumerate(buttons):

        row = index // 3
        column = index % 3

        tk.Button(
            control,
            text=text,
            width=20,
            command=command
        ).grid(
            row=row,
            column=column,
            padx=5,
            pady=5
        )


# ============================================================
# DELETE STUDENT
# ============================================================

def delete_student():

    window = tk.Toplevel(root)

    window.title(
        "Delete Student"
    )

    window.geometry(
        "450x350"
    )

    tk.Label(
        window,
        text="DELETE STUDENT",
        font=("Arial", 18, "bold")
    ).pack(
        pady=20
    )

    tk.Label(
        window,
        text="Student ID:"
    ).pack(
        pady=5
    )

    id_entry = tk.Entry(
        window,
        width=30
    )

    id_entry.pack()

    def delete_one():

        student_id = (
            id_entry.get()
            .strip()
            .upper()
        )

        student = find_student(
            student_id
        )

        if student is None:

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=window
            )

            return

        confirmation = messagebox.askyesno(
            "Confirm Delete",
            f"Delete {student['name']}?",
            parent=window
        )

        if confirmation:

            success = delete_student_by_id(
                student_id
            )

            if success:

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully.",
                    parent=window
                )

                window.destroy()

    def delete_all():

        students = load_students()

        total = len(students)

        if total == 0:

            messagebox.showinfo(
                "No Students",
                "There are no students to delete.",
                parent=window
            )

            return

        confirmation = messagebox.askyesno(
            "Delete All Students",
            f"There are {total} students.\n\n"
            f"Are you sure you want to delete "
            f"ALL {total} students?",
            parent=window
        )

        if confirmation:

            deleted = delete_all_students()

            messagebox.showinfo(
                "Success",
                f"All {deleted} students have been deleted.",
                parent=window
            )

            window.destroy()

    tk.Button(
        window,
        text="Delete One Student",
        width=25,
        height=2,
        command=delete_one
    ).pack(
        pady=15
    )

    tk.Button(
        window,
        text="Delete All Students",
        width=25,
        height=2,
        command=delete_all
    ).pack(
        pady=10
    )

    tk.Button(
        window,
        text="Cancel",
        width=25,
        height=2,
        command=window.destroy
    ).pack(
        pady=10
    )


# ============================================================
# EXIT
# ============================================================

def exit_program():
    root.destroy()


# ============================================================
# MAIN UI
# ============================================================

tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold")
).pack(
    pady=30
)

button_frame = tk.Frame(root)

button_frame.pack(
    pady=20
)

buttons = [
    (
        "Add Student Details",
        add_student
    ),
    (
        "Add Examination Record",
        add_examination
    ),
    (
        "View Students",
        view_students
    ),
    (
        "Student Reports",
        reports
    ),
    (
        "Delete Student",
        delete_student
    ),
    (
        "Exit",
        exit_program
    )
]


for index, (
    text,
    command
) in enumerate(buttons):

    row = index // 2
    column = index % 2

    tk.Button(
        button_frame,
        text=text,
        width=25,
        height=3,
        command=command
    ).grid(
        row=row,
        column=column,
        padx=10,
        pady=10
    )


# ============================================================
# START APPLICATION
# ============================================================

root.mainloop()