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

    while True:
        name = input("Enter the name of student: ")
        if not name.replace(" ", "").isalpha():
            print("Invalid Name")
            continue

        else:
            break

    while True:
        try:
            roll = int(input("Enter the roll no.: "))
            if roll <= 0:
                print("Invalid Roll No.")
                continue

        except ValueError:
            print("Invalid Roll No.")

        else:
            break

    while True:
        try:
            subject_num = int(input("Enter number of subject: "))
            if subject_num <= 0:
                print("Invalid subject Number.")
                continue

        except ValueError:
            print("Invalid Subject Number")

        else:
            break

    while True:
        try:
            # maximum marks for each subject
            max_marks = int(input("Enter the maximum marks: "))
            if max_marks <= 0:
                print(
                    "Invalid maximum marks, maximum marks can't be 0 or negative values.")
                continue

        except ValueError:
            print("Invalid maximum marks")

        else:
            break

    return name, roll, subject_num, max_marks


def stud_subjects():
    pass


def stud_marks():
    pass


def percentage():
    pass


def grade():
    pass


def display():
    pass


def main():
    pass


if __name__ == "__main__":
    main()
