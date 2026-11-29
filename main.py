
student_name = input("Enter your name: ")

marks = []

# Get 3 valid marks
for i in range(1, 4):
    while True:
        try:
            mark = int(input(f"Enter mark {i}: "))

            if mark < 0 or mark > 100:
                print("Invalid mark! Enter a mark between 0 and 100.")
            else:
                marks.append(mark)
                break

        except ValueError:
            print("Please enter a valid number.")

# Calculate results only after all marks are valid
total = sum(marks)
average = total / 3

# Grade calculation
if any(mark < 35 for mark in marks):
    grade = "Fail"
elif average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

# Display results
print("\n----- Student Result -----")
print("Student Name:", student_name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
