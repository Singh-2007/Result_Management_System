# Student Result Management System

A full-stack web application built with **Python**, **Flask**, and **SQLite** for managing student records and academic performance. The application provides a clean dashboard to add and search students, allocate subject-wise marks, calculate grade classifications automatically, and maintain relational data integrity.

---

## Key Features

- **Student Management:** Add new students with server-side input validation (non-empty checks, roll number format validation, and duplicate primary key prevention).
- **Live Search & Filtering:** Instant client-side search on the main dashboard by student name or roll number.
- **Subject Marks Allocation:** Add course codes and marks (`0–100` scale with decimal support) directly from an individual student's report card view.
- **Automated Grade Classification:** Dynamically evaluates and displays letter grades (`A+`, `A`, `B`, `C`) based on marks obtained.
- **Relational Integrity & Cascade Delete:** Deleting a student record automatically removes all associated result entries via SQLAlchemy `cascade="all, delete-orphan"` rules.
- **Flash Notifications:** Real-time user feedback for successful actions, validation errors, and warnings.

---

## Tech Stack

- **Backend:** Python 3, Flask, Flask-SQLAlchemy
- **Database:** SQLite (`site.db`)
- **Frontend:** HTML5, CSS3, Jinja2 Templates, Vanilla JavaScript, Font Awesome

---

## Database Schema

The application uses a one-to-many relational schema between `Student` and `Result`:

### `student` Table
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `roll_number` | `VARCHAR(20)` | Primary Key | Unique student roll number |
| `name` | `VARCHAR(100)` | Not Null | Full name of the student |
| `branch` | `VARCHAR(50)` | Nullable | Academic department/branch (optional) |

### `result` Table
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | Primary Key | Auto-incrementing record ID |
| `student_roll` | `VARCHAR(20)` | Foreign Key (`student.roll_number`), Not Null | Links marks to a student |
| `course_code` | `VARCHAR(20)` | Not Null | Subject/course identifier (stored uppercase) |
| `marks` | `FLOAT` | Not Null | Marks obtained (`0.0` – `100.0`) |

---

## Project Structure

```text
Result_Management_System/
├── app.py                  # Flask application, SQLAlchemy models, and route handlers
├── templates/
│   ├── index.html          # Main dashboard with student list and live search
│   ├── add_student.html    # Form to register a new student
│   └── results.html        # Individual student report card and marks entry form
├── static/
│   └── style.css           # Application styling
├── .gitignore              # Excludes __pycache__/ and instance/
└── README.md               # Project documentation
