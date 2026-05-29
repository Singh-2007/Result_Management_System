from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Flash messages ko safely handle karne ke liye secret key
app.secret_key = "super_secret_key_for_result_management"

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ==========================================
# DATABASE MODELS
# ==========================================
class Student(db.Model):
    roll_number = db.Column(db.String(20), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    branch = db.Column(db.String(50), nullable=True)  # Optional field for branch/department
    # Cascade delete taaki student delete hote hi uske marks bhi delete ho jayein
    results = db.relationship('Result', backref='student_profile', cascade="all, delete-orphan", lazy=True)
    
    def __repr__(self):
        return f"Student('{self.name}', '{self.roll_number}')"

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_roll = db.Column(db.String(20), db.ForeignKey('student.roll_number'), nullable=False)
    course_code = db.Column(db.String(20), nullable=False)
    marks = db.Column(db.Float, nullable=False)

# ==========================================
# ROUTES & LOGIC
# ==========================================

# 1. Home Page / Dashboard
@app.route("/")
@app.route("/index")
def index():
    students = Student.query.all()
    return render_template("index.html", students=students)

# 2. Add New Student (With Validation)
@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        roll = request.form.get("roll_number").strip()
        name = request.form.get("name").strip()
        
        if not roll or not name:
            flash("All fields are required!", "danger")
            return redirect(url_for("add_student"))
            
        if roll.isalpha():
            flash("Roll Number must contain digits/numbers!", "danger")
            return redirect(url_for("add_student"))

        existing_student = Student.query.get(roll)
        if existing_student:
            flash("Student with this Roll Number already exists!", "warning")
            return redirect(url_for("index"))

        new_student = Student(roll_number=roll, name=name)
        db.session.add(new_student)
        db.session.commit()
        
        flash(f"Student {name} added successfully!", "success")
        return redirect(url_for("index"))
        
    return render_template("add_student.html")

# 3. Delete Student Route (NEW FEATURE)
@app.route("/delete_student/<roll_number>", methods=["POST"])
def delete_student(roll_number):
    student_to_delete = Student.query.get_or_404(roll_number)
    try:
        db.session.delete(student_to_delete)
        db.session.commit()
        flash("Student and their marks deleted successfully!", "success")
    except Exception as e:
        flash("There was an issue deleting the student record.", "danger")
    return redirect(url_for("index"))

# 4. View Results 
@app.route("/view_results/<roll_number>")
def view_results(roll_number):
    student = Student.query.get_or_404(roll_number)
    results = Result.query.filter_by(student_roll=roll_number).all()
    return render_template("results.html", student=student, results=results)

# 5. Add Marks Directly From UI (NEW FEATURE)
@app.route("/add_marks/<roll_number>", methods=["POST"])
def add_marks(roll_number):
    course = request.form.get("course_code").strip().upper()
    marks_obtained = request.form.get("marks")
    
    if not course or not marks_obtained:
        flash("Course code and marks cannot be empty!", "danger")
        return redirect(url_for("view_results", roll_number=roll_number))
        
    try:
        marks_float = float(marks_obtained)
        if marks_float < 0 or marks_float > 100:
            flash("Marks must be between 0 and 100!", "danger")
            return redirect(url_for("view_results", roll_number=roll_number))
            
        new_mark = Result(student_roll=roll_number, course_code=course, marks=marks_float)
        db.session.add(new_mark)
        db.session.commit()
        flash(f"Marks added successfully for {course}!", "success")
    except ValueError:
        flash("Invalid marks format!", "danger")
        
    return redirect(url_for("view_results", roll_number=roll_number))

# ==========================================
# APP RUNNER
# ==========================================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)