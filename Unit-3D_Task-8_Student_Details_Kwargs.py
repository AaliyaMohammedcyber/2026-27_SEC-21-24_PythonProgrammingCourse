def student_details(**details):
    print("Student Details")

    for key, value in details.items():
        print(key, ":", value)


student_details(
    name="Rahul",
    roll_no=101,
    subject="Python"
)