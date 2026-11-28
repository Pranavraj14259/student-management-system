def get_valid_name():
    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name

        print("Name cannot be empty. Please try again.")


def get_valid_age():
    while True:
        try:
            age = int(input("Enter student age: "))

            if age > 0:
                return age

            print("Age must be greater than 0.")

        except ValueError:
            print("Please enter a valid number.")


def get_valid_marks():
    while True:
        try:
            marks = float(
                input("Enter student marks (0-100): ")
            )

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def get_valid_attendance():
    while True:
        try:
            attendance = float(
                input("Enter attendance percentage (0-100): ")
            )

            if 0 <= attendance <= 100:
                return attendance

            print("Attendance must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")