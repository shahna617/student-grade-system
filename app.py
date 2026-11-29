
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    # Get student details from HTML form
    student_name = request.form.get("student_name", "").strip()

    try:
        mark1 = int(request.form.get("mark1", ""))
        mark2 = int(request.form.get("mark2", ""))
        mark3 = int(request.form.get("mark3", ""))

    except ValueError:
        return render_template(
            "index.html",
            error="Please enter valid whole-number marks."
        )

    # Validate student name
    if not student_name:
        return render_template(
            "index.html",
            error="Please enter the student's name."
        )

    # Validate marks
    marks = [mark1, mark2, mark3]

    if any(mark < 0 or mark > 100 for mark in marks):
        return render_template(
            "index.html",
            error="Marks must be between 0 and 100."
        )

    # Calculate total and average
    total = sum(marks)
    average = total / 3

    # Calculate grade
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

    # Send results to HTML
  
    result = {
    "name": student_name,
    "mark1": mark1,
    "mark2": mark2,
    "mark3": mark3,
    "total": total,
    "average": round(average, 2),
    "grade": grade
    }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
