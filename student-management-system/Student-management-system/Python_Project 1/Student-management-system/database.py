import sqlite3


DATABASE_NAME = "students.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    return connection


# ============================================================
# CREATE / MIGRATE DATABASE
# ============================================================

def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # --------------------------------------------------------
    # CHECK STUDENTS TABLE
    # --------------------------------------------------------

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name = 'students'
    """)

    students_exists = (
        cursor.fetchone() is not None
    )

    # --------------------------------------------------------
    # CREATE STUDENTS TABLE
    # --------------------------------------------------------

    if not students_exists:

        cursor.execute("""
            CREATE TABLE students (
                id TEXT PRIMARY KEY,

                name TEXT,
                age INTEGER,
                dob TEXT,

                father_name TEXT,
                mother_name TEXT,

                father_phone TEXT,
                father_email TEXT,

                mother_phone TEXT,
                mother_email TEXT,

                student_phone TEXT,
                student_email TEXT,

                gender TEXT,
                caste TEXT,
                course TEXT,

                application_number TEXT,
                roll_number TEXT,

                joining_year INTEGER,
                course_duration_years INTEGER,
                current_semester INTEGER,

                marks REAL,
                attendance REAL,
                grade TEXT
            )
        """)

    else:

        # ----------------------------------------------------
        # CHECK EXISTING COLUMNS
        # ----------------------------------------------------

        columns = cursor.execute(
            "PRAGMA table_info(students)"
        ).fetchall()

        column_names = {
            column[1]
            for column in columns
        }

        # Check whether old marks/attendance/grade columns
        # were created using NOT NULL.
        marks_not_null = False
        attendance_not_null = False
        grade_not_null = False

        for column in columns:

            if column[1] == "marks":
                marks_not_null = column[3] == 1

            elif column[1] == "attendance":
                attendance_not_null = column[3] == 1

            elif column[1] == "grade":
                grade_not_null = column[3] == 1

        # ----------------------------------------------------
        # REBUILD TABLE IF OLD NOT NULL CONSTRAINT EXISTS
        # ----------------------------------------------------

        if (
            marks_not_null
            or attendance_not_null
            or grade_not_null
        ):

            cursor.execute("""
                CREATE TABLE students_new (
                    id TEXT PRIMARY KEY,

                    name TEXT,
                    age INTEGER,
                    dob TEXT,

                    father_name TEXT,
                    mother_name TEXT,

                    father_phone TEXT,
                    father_email TEXT,

                    mother_phone TEXT,
                    mother_email TEXT,

                    student_phone TEXT,
                    student_email TEXT,

                    gender TEXT,
                    caste TEXT,
                    course TEXT,

                    application_number TEXT,
                    roll_number TEXT,

                    joining_year INTEGER,
                    course_duration_years INTEGER,
                    current_semester INTEGER,

                    marks REAL,
                    attendance REAL,
                    grade TEXT
                )
            """)

            wanted_columns = [
                "id",
                "name",
                "age",
                "dob",
                "father_name",
                "mother_name",
                "father_phone",
                "father_email",
                "mother_phone",
                "mother_email",
                "student_phone",
                "student_email",
                "gender",
                "caste",
                "course",
                "application_number",
                "roll_number",
                "joining_year",
                "course_duration_years",
                "current_semester",
                "marks",
                "attendance",
                "grade"
            ]

            existing_columns = [
                column
                for column in wanted_columns
                if column in column_names
            ]

            columns_text = ", ".join(
                existing_columns
            )

            cursor.execute(
                f"""
                INSERT INTO students_new
                ({columns_text})
                SELECT
                    {columns_text}
                FROM students
                """
            )

            cursor.execute(
                "DROP TABLE students"
            )

            cursor.execute(
                """
                ALTER TABLE students_new
                RENAME TO students
                """
            )

        else:

            # ------------------------------------------------
            # ADD ANY OTHER MISSING COLUMNS
            # ------------------------------------------------

            required_columns = {
                "name": "TEXT",
                "age": "INTEGER",
                "dob": "TEXT",

                "father_name": "TEXT",
                "mother_name": "TEXT",

                "father_phone": "TEXT",
                "father_email": "TEXT",

                "mother_phone": "TEXT",
                "mother_email": "TEXT",

                "student_phone": "TEXT",
                "student_email": "TEXT",

                "gender": "TEXT",
                "caste": "TEXT",
                "course": "TEXT",

                "application_number": "TEXT",
                "roll_number": "TEXT",

                "joining_year": "INTEGER",
                "course_duration_years": "INTEGER",
                "current_semester": "INTEGER",

                "marks": "REAL",
                "attendance": "REAL",
                "grade": "TEXT"
            }

            for column, data_type in required_columns.items():

                if column not in column_names:

                    cursor.execute(
                        f"""
                        ALTER TABLE students
                        ADD COLUMN {column}
                        {data_type}
                        """
                    )

    # ========================================================
    # EXAMINATION TABLE
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS examinations (
            exam_id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id TEXT NOT NULL,

            semester INTEGER,
            subject TEXT NOT NULL,
            exam_name TEXT,

            marks_obtained REAL,
            maximum_marks REAL,

            grade TEXT,
            result TEXT,

            FOREIGN KEY(student_id)
                REFERENCES students(id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def initialize_database():
    create_tables()


# ============================================================
# ADD STUDENT
# ============================================================

def add_student_to_database(student):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students (
            id,
            name,
            age,
            dob,

            father_name,
            mother_name,

            father_phone,
            father_email,

            mother_phone,
            mother_email,

            student_phone,
            student_email,

            gender,
            caste,
            course,

            application_number,
            roll_number,

            joining_year,
            course_duration_years,
            current_semester,

            marks,
            attendance,
            grade
        )
        VALUES (
            ?, ?, ?, ?,
            ?, ?,
            ?, ?,
            ?, ?,
            ?, ?,
            ?, ?, ?,
            ?, ?,
            ?, ?, ?,
            ?, ?, ?
        )
    """, (
        student.get("id"),
        student.get("name"),
        student.get("age"),
        student.get("dob"),

        student.get("father_name"),
        student.get("mother_name"),

        student.get("father_phone"),
        student.get("father_email"),

        student.get("mother_phone"),
        student.get("mother_email"),

        student.get("student_phone"),
        student.get("student_email"),

        student.get("gender"),
        student.get("caste"),
        student.get("course"),

        student.get("application_number"),
        student.get("roll_number"),

        student.get("joining_year"),
        student.get("course_duration_years"),
        student.get("current_semester"),

        # These can be NULL
        student.get("marks"),
        student.get("attendance"),
        student.get("grade")
    ))

    connection.commit()
    connection.close()


# ============================================================
# LOAD ALL STUDENTS
# ============================================================

def load_students():

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            age,
            dob,

            father_name,
            mother_name,

            father_phone,
            father_email,

            mother_phone,
            mother_email,

            student_phone,
            student_email,

            gender,
            caste,
            course,

            application_number,
            roll_number,

            joining_year,
            course_duration_years,
            current_semester,

            marks,
            attendance,
            grade

        FROM students

        ORDER BY name
    """)

    rows = cursor.fetchall()

    connection.close()

    students = []

    for row in rows:

        students.append({

            "id": row[0],

            "name": row[1] or "",
            "age": row[2],
            "dob": row[3] or "",

            "father_name": row[4] or "",
            "mother_name": row[5] or "",

            "father_phone": row[6] or "",
            "father_email": row[7] or "",

            "mother_phone": row[8] or "",
            "mother_email": row[9] or "",

            "student_phone": row[10] or "",
            "student_email": row[11] or "",

            "gender": row[12] or "",
            "caste": row[13] or "",
            "course": row[14] or "",

            "application_number":
                row[15] or "",

            "roll_number":
                row[16] or "",

            "joining_year":
                row[17],

            "course_duration_years":
                row[18],

            "current_semester":
                row[19] or 1,

            "marks":
                row[20],

            "attendance":
                row[21],

            "grade":
                row[22] or ""
        })

    return students


# ============================================================
# FIND STUDENT
# ============================================================

def find_student(student_id):

    students = load_students()

    for student in students:

        if student["id"] == student_id:
            return student

    return None


# ============================================================
# UPDATE STUDENT
# ============================================================

def update_student_in_database(student):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students

        SET
            name = ?,
            age = ?,
            dob = ?,

            father_name = ?,
            mother_name = ?,

            father_phone = ?,
            father_email = ?,

            mother_phone = ?,
            mother_email = ?,

            student_phone = ?,
            student_email = ?,

            gender = ?,
            caste = ?,
            course = ?,

            joining_year = ?,
            course_duration_years = ?,
            current_semester = ?,

            marks = ?,
            attendance = ?,
            grade = ?

        WHERE id = ?
    """, (
        student.get("name"),
        student.get("age"),
        student.get("dob"),

        student.get("father_name"),
        student.get("mother_name"),

        student.get("father_phone"),
        student.get("father_email"),

        student.get("mother_phone"),
        student.get("mother_email"),

        student.get("student_phone"),
        student.get("student_email"),

        student.get("gender"),
        student.get("caste"),
        student.get("course"),

        student.get("joining_year"),
        student.get("course_duration_years"),
        student.get("current_semester"),

        student.get("marks"),
        student.get("attendance"),
        student.get("grade"),

        student.get("id")
    ))

    updated = cursor.rowcount

    connection.commit()
    connection.close()

    return updated > 0


# ============================================================
# DELETE ONE STUDENT
# ============================================================

def delete_student_by_id(student_id):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM examinations
        WHERE student_id = ?
        """,
        (student_id,)
    )

    cursor.execute(
        """
        DELETE FROM students
        WHERE id = ?
        """,
        (student_id,)
    )

    deleted = cursor.rowcount

    connection.commit()
    connection.close()

    return deleted > 0


# ============================================================
# DELETE ALL STUDENTS
# ============================================================

def delete_all_students():

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    total_students = (
        cursor.fetchone()[0]
    )

    # Delete examination records first
    cursor.execute(
        "DELETE FROM examinations"
    )

    # Then delete students
    cursor.execute(
        "DELETE FROM students"
    )

    connection.commit()
    connection.close()

    return total_students


# ============================================================
# ADD EXAMINATION RECORD
# ============================================================

def add_exam_record(
    student_id,
    semester,
    subject,
    exam_name,
    marks_obtained,
    maximum_marks
):

    initialize_database()

    if maximum_marks <= 0:
        raise ValueError(
            "Maximum marks must be greater than zero."
        )

    if marks_obtained < 0:
        raise ValueError(
            "Marks cannot be negative."
        )

    if marks_obtained > maximum_marks:
        raise ValueError(
            "Marks obtained cannot exceed maximum marks."
        )

    percentage = (
        marks_obtained /
        maximum_marks
    ) * 100

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"

    result = (
        "PASS"
        if percentage >= 50
        else "FAIL"
    )

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO examinations (
            student_id,
            semester,
            subject,
            exam_name,
            marks_obtained,
            maximum_marks,
            grade,
            result
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        semester,
        subject,
        exam_name,
        marks_obtained,
        maximum_marks,
        grade,
        result
    ))

    connection.commit()
    connection.close()


# ============================================================
# GET EXAMINATION RECORDS
# ============================================================

def get_exam_records(student_id):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            exam_id,
            semester,
            subject,
            exam_name,
            marks_obtained,
            maximum_marks,
            grade,
            result

        FROM examinations

        WHERE student_id = ?

        ORDER BY semester, subject
    """, (
        student_id,
    ))

    rows = cursor.fetchall()

    connection.close()

    records = []

    for row in rows:

        records.append({

            "exam_id": row[0],

            "semester": row[1],

            "subject": row[2],

            "exam_name": row[3],

            "marks_obtained": row[4],

            "maximum_marks": row[5],

            "grade": row[6],

            "result": row[7]
        })

    return records


# ============================================================
# DELETE EXAMINATION RECORD
# ============================================================

def delete_exam_record(exam_id):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM examinations
        WHERE exam_id = ?
        """,
        (exam_id,)
    )

    deleted = cursor.rowcount

    connection.commit()
    connection.close()

    return deleted > 0


# ============================================================
# GENERATE APPLICATION NUMBER
# ============================================================

def generate_application_number(joining_year):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT application_number
        FROM students
        WHERE application_number LIKE ?
        ORDER BY application_number DESC
        LIMIT 1
    """, (
        f"APP-{joining_year}-%",
    ))

    row = cursor.fetchone()

    if row is None:

        number = 1

    else:

        try:

            number = (
                int(
                    row[0].split("-")[-1]
                ) + 1
            )

        except (
            ValueError,
            IndexError
        ):

            number = 1

    connection.close()

    return (
        f"APP-{joining_year}-"
        f"{number:04d}"
    )


# ============================================================
# GENERATE ROLL NUMBER
# ============================================================

def generate_roll_number(joining_year):

    initialize_database()

    connection = get_connection()
    cursor = connection.cursor()

    prefix = str(joining_year)[-2:]

    cursor.execute("""
        SELECT roll_number
        FROM students
        WHERE roll_number LIKE ?
        ORDER BY roll_number DESC
        LIMIT 1
    """, (
        f"{prefix}%",
    ))

    row = cursor.fetchone()

    if row is None:

        number = 1

    else:

        try:

            number = (
                int(row[0][2:])
                + 1
            )

        except (
            ValueError,
            IndexError
        ):

            number = 1

    connection.close()

    return f"{prefix}{number:04d}"