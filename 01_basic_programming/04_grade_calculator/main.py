# INPUT:-
# Student Name
# Student Roll No.
# No. of Subject
# Marks of each Subject (MAX marks: 100)

# PROCESS:-
# Total Marks
# Percentage
# Grade
# 90-100 % = A+
# 80-89 % = A
# 70-79 % = B
# 60-69 % = C
# 40-59% = D
# < 40% = F
# Pass/Fail

# OUTPUT:-
# Student Name
# Student Roll No.
# Total Marks
# Grade
# Pass/Fail

def stud_detail():

    # Student Name
    while True:
        name = input("Enter the name of student: ")
        if not name.replace(" ", "").isalpha():
            print("Invalid Name")
            continue

        else:
            break

    # Student Roll No.
    while True:
        try:
            roll = int(input("Enter the roll no.: "))
            if roll <= 0:
                print("Invalid Roll No., it can't be 0 or negative.")
                continue

        except ValueError:
            print("Invalid Roll No.")

        else:
            break

    return name, roll


def stud_subjects():

    subjects = {}

    # maximum marks for each subject
    while True:
        try:
            max_marks = int(input("Enter the maximum marks: "))
            if max_marks <= 0:
                print(
                    "Invalid maximum marks, maximum marks can't be 0 or negative values.")
                continue

        except ValueError:
            print("Invalid maximum marks")

        else:
            break

    # Number of subjects
    while True:
        try:
            subject_num = int(input("Enter number of subject: "))
            if subject_num <= 0:
                print("Invalid subject Number, subject can't be 0")
                continue

        except ValueError:
            print("Invalid Subject Number")

        else:
            break

    # Collect subject names
    for i in range(subject_num):
        while True:
            subject = input(f"Enter student {i+1} name: ")

            if not subject.replace(" ", "").isalpha():
                print("Invalid subject name.")
                continue

            if subject in subjects:
                print("subject already exists.")
                continue

            subjects[subject] = None
            break

    # Collect Subject marks
    for subject in subjects:
        while True:
            try:
                marks = int(input(f"Enter marks for {subject}: "))
                if marks < 0 or marks > max_marks:
                    print("Invalid marks.")
                    continue

            except ValueError:
                print("Enter a valid number.")

            else:
                subjects[subject] = marks
                break

    return subjects, subject_num


def stud_marks(subjects, stud_num):

    total_marks = sum(subjects.values())
    average_marks = total_marks / stud_num

    return total_marks, average_marks


def percentage(total, max_marks):
    pass


def grade():
    pass


def display():
    pass


def main():
    name, roll = stud_detail()

    print(f"Name: {name} \nRoll No.{roll}")

    subject, stud_num = stud_subjects()
    total, average = stud_marks(subject, stud_num)

    print(f"Total marks: {total}")
    print(f"Average marks: {average}")


if __name__ == "__main__":
    main()
