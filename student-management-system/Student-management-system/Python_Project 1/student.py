class Student:
    def __init__(
        self,
        student_id,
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
        application_number=None,
        roll_number=None,
        joining_year=None,
        course_duration_years=None,
        current_semester=1
    ):
        self.id = student_id
        self.name = name
        self.age = age
        self.dob = dob

        self.father_name = father_name
        self.mother_name = mother_name

        self.father_phone = father_phone
        self.father_email = father_email

        self.mother_phone = mother_phone
        self.mother_email = mother_email

        self.student_phone = student_phone
        self.student_email = student_email

        self.gender = gender
        self.caste = caste
        self.course = course

        self.application_number = application_number
        self.roll_number = roll_number

        self.joining_year = joining_year
        self.course_duration_years = course_duration_years
        self.current_semester = current_semester

    def get_academic_year(self):
        return (self.current_semester + 1) // 2

    def get_total_semesters(self):
        if self.course_duration_years:
            return self.course_duration_years * 2

        return 0

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "dob": self.dob,

            "father_name": self.father_name,
            "mother_name": self.mother_name,

            "father_phone": self.father_phone,
            "father_email": self.father_email,

            "mother_phone": self.mother_phone,
            "mother_email": self.mother_email,

            "student_phone": self.student_phone,
            "student_email": self.student_email,

            "gender": self.gender,
            "caste": self.caste,
            "course": self.course,

            "application_number": self.application_number,
            "roll_number": self.roll_number,

            "joining_year": self.joining_year,
            "course_duration_years":
                self.course_duration_years,

            "current_semester":
                self.current_semester
        }