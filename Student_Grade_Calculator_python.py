name = input("Enter student name: ").strip()
subjects = ["English", "Mathematics", "Science"]

if not name:
    print("Name cannot be empty.")
else:
    marks = []
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")

    average = sum(marks) / len(marks)
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    result = "PASS" if all(mark >= 35 for mark in marks) else "FAIL"
    print(f"\\nStudent: {name}")
    print(f"Total: {sum(marks):.1f}/{len(subjects) * 100}")
    print(f"Average: {average:.1f}%")
    print(f"Grade: {grade}")
    print(f"Result: {result}")
