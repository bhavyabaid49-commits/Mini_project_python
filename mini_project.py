"""
Smart Campus Information System
Integrated mini-project combining all lab modules.
Developed for DSCE, Bangalore.
"""

import os
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Global storage & custom exception (Lab 7)
# ------------------------------------------------------------
student_database = []          # holds all student records
next_student_id = 101          # auto-incrementing ID

class EmptyDirectoryError(Exception):
    """Custom exception raised when a scanned folder contains no files."""
    pass

# ------------------------------------------------------------
# Lab 1: Student registration + grade evaluation
# ------------------------------------------------------------
def add_new_student():
    global next_student_id
    print("\n=== New Student Registration ===")
    name = input("Full name: ").strip()

    try:
        math_score = float(input("Mathematics score (0-100): "))
        science_score = float(input("Science score (0-100): "))
        english_score = float(input("English score (0-100): "))
    except ValueError:
        print("Error: Please enter numeric values only.")
        return

    # Compute average and assign grade/remark
    average = (math_score + science_score + english_score) / 3
    average = round(average, 2)

    if 90 <= average <= 100:
        grade, remark = "A", "Excellent"
    elif average >= 75:
        grade, remark = "B", "Very Good"
    elif average >= 60:
        grade, remark = "C", "Good"
    elif average >= 40:
        grade, remark = "D", "Average"
    else:
        grade, remark = "F", "Needs Improvement"

    # Build student record
    record = {
        "id": next_student_id,
        "name": name,
        "math": math_score,
        "science": science_score,
        "english": english_score,
        "avg_score": average,
        "grade": grade,
        "remark": remark,
        "courses": []          # to store enrolled courses (Lab 2)
    }
    student_database.append(record)
    print(f"\nStudent {name} registered successfully. ID: {next_student_id}")
    print(f"Average: {average} | Grade: {grade} | {remark}")
    next_student_id += 1

# ------------------------------------------------------------
# Lab 2: Course enrollment (max 5 courses)
# ------------------------------------------------------------
def enroll_course_for_student():
    print("\n=== Course Enrollment ===")
    if not student_database:
        print("No students found. Please register a student first.")
        return

    try:
        sid = int(input("Enter Student ID: "))
    except ValueError:
        print("Invalid ID format.")
        return

    student = next((s for s in student_database if s["id"] == sid), None)
    if not student:
        print("Student not found.")
        return

    max_courses = 5
    print(f"Enrolling courses for {student['name']} (max {max_courses})")
    while len(student["courses"]) < max_courses:
        course_name = input("Course name (or 'done' to finish): ").strip()
        if course_name.lower() == "done":
            break
        cred_input = input("Credits: ").strip()
        if not cred_input.isdigit() or int(cred_input) <= 0:
            print("Invalid credits. Must be a positive integer. Skipping...")
            continue
        student["courses"].append((course_name, int(cred_input)))
        print(f"Added: {course_name} ({cred_input} credits)")

    print(f"\n{student['name']} is enrolled in {len(student['courses'])} course(s).")

# ------------------------------------------------------------
# Lab 3: Event participation using sets
# ------------------------------------------------------------
def analyze_event_attendance():
    print("\n=== Event Participation Analysis ===")
    # Hardcoded participant sets (as per lab manual)
    event_A = {"Priya", "Rahul", "Anita", "Kiran"}
    event_B = {"Rahul", "Anita", "Sneha"}

    common = event_A & event_B
    all_participants = event_A | event_B
    only_A = event_A - event_B

    print(f"Event A attendees: {event_A}")
    print(f"Event B attendees: {event_B}")
    print(f"Attended both (intersection): {common}")
    print(f"All attendees (union): {all_participants}")
    print(f"Only Event A (difference): {only_A}")

# ------------------------------------------------------------
# Lab 4: Sorting (Bubble Sort) & Binary Search on student IDs
# ------------------------------------------------------------
def sort_and_find_id():
    print("\n=== Sorting & Searching Student IDs ===")
    if not student_database:
        print("No student records available.")
        return

    ids_list = [s["id"] for s in student_database]
    print(f"Original IDs: {ids_list}")

    # Bubble sort
    n = len(ids_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if ids_list[j] > ids_list[j + 1]:
                ids_list[j], ids_list[j + 1] = ids_list[j + 1], ids_list[j]
    print(f"Sorted IDs (Bubble sort): {ids_list}")

    # Binary search
    try:
        target = int(input("Enter ID to search: "))
    except ValueError:
        print("Invalid input.")
        return

    low, high = 0, len(ids_list) - 1
    position = -1
    while low <= high:
        mid = (low + high) // 2
        if ids_list[mid] == target:
            position = mid
            break
        elif ids_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    if position != -1:
        print(f"ID {target} found at sorted index {position}.")
    else:
        print(f"ID {target} not found.")

# ------------------------------------------------------------
# Lab 5: Fee calculation using functions
# ------------------------------------------------------------
def calculate_total_fee(tuition, hostel=0, transport=0):
    """Return sum of all fee components."""
    return tuition + hostel + transport

def fee_calculation_menu():
    print("\n=== Fee Calculation ===")
    try:
        tuition_fee = float(input("Tuition fee: "))
        hostel_fee = float(input("Hostel fee (0 if none): "))
        transport_fee = float(input("Transport fee (0 if none): "))
        total = calculate_total_fee(tuition_fee, hostel_fee, transport_fee)
        print(f"Total fee payable: {total}")
    except ValueError:
        print("Invalid number entered.")

# ------------------------------------------------------------
# Lab 6: File manager – save records to text file and generate report
# ------------------------------------------------------------
def handle_file_storage():
    print("\n=== File Management ===")
    if not student_database:
        print("No student data to save.")
        return

    filename = "student_records.txt"
    try:
        with open(filename, "w") as f:
            for stu in student_database:
                f.write(f"ID:{stu['id']}, Name:{stu['name']}, "
                        f"Math:{stu['math']}, Science:{stu['science']}, "
                        f"English:{stu['english']}, Average:{stu['avg_score']}, "
                        f"Grade:{stu['grade']}\n")
        print(f"Records successfully written to {filename}.")

        # Generate report from the same file
        total_avg_sum = 0.0
        top_student = None
        top_avg = -1.0
        student_count = 0
        with open(filename, "r") as f:
            for line in f:
                # Extract average score from each line
                parts = line.strip().split(",")
                for part in parts:
                    if "Average:" in part:
                        avg_val = float(part.split(":")[1])
                        total_avg_sum += avg_val
                        student_count += 1
                        if avg_val > top_avg:
                            top_avg = avg_val
                            # Extract name from same line
                            for p in parts:
                                if "Name:" in p:
                                    top_student = p.split(":")[1]
                                    break
                        break

        if student_count > 0:
            system_avg = total_avg_sum / student_count
            print(f"\n--- Report from {filename} ---")
            print(f"Total students: {student_count}")
            print(f"Average system marks: {system_avg:.2f}")
            print(f"Top student: {top_student} with {top_avg} marks")
    except Exception as e:
        print(f"File error: {e}")

# ------------------------------------------------------------
# Lab 7: Directory scanner with custom exception
# ------------------------------------------------------------
def scan_directory():
    print("\n=== Directory Scanner ===")
    path = input("Enter directory path (Enter for current): ").strip()
    if path == "":
        path = "."

    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Path does not exist: {path}")

        print(f"\nScanning: {path}\n")
        empty_flag = True

        for root, dirs, files in os.walk(path):
            level = root.replace(path, "").count(os.sep)
            indent = "    " * level
            print(f"{indent}{os.path.basename(root)}/")
            sub_indent = "    " * (level + 1)
            for f in files:
                print(f"{sub_indent}{f}")
                empty_flag = False

        if empty_flag:
            raise EmptyDirectoryError(f"Empty folder detected: {path}")

    except FileNotFoundError as err:
        print(f"Error: {err}")
    except EmptyDirectoryError as err:
        print(f"Custom error: {err}")
    except Exception as err:
        print(f"Unexpected error: {err}")

# ------------------------------------------------------------
# Lab 8: Performance analytics using Pandas, NumPy, Matplotlib
# ------------------------------------------------------------
def performance_analysis():
    print("\n=== Performance Analytics ===")
    if not student_database:
        print("No student data. Please register students first.")
        return

    csv_file = "student_performance.csv"
    # Create DataFrame from global database
    df = pd.DataFrame([
        {
            "Name": s["name"],
            "Math": s["math"],
            "Science": s["science"],
            "English": s["english"]
        }
        for s in student_database
    ])
    df.to_csv(csv_file, index=False)
    print(f"Data exported to {csv_file}")

    # Read and analyze
    df = pd.read_csv(csv_file)
    print("\n--- Statistical Summary (Pandas) ---")
    print(df.describe())

    # NumPy operations
    score_matrix = df[["Math", "Science", "English"]].to_numpy()
    subject_means = np.mean(score_matrix, axis=0)
    print("\n--- NumPy Analysis ---")
    print(f"Mean scores (Math, Science, English): {subject_means}")

    # Top performers per subject
    print("\n--- Top Performers ---")
    print(f"Math top: {df.loc[df['Math'].idxmax(), 'Name']}")
    print(f"Science top: {df.loc[df['Science'].idxmax(), 'Name']}")
    print(f"English top: {df.loc[df['English'].idxmax(), 'Name']}")

    # Plot 1: Average scores per subject
    plt.figure(figsize=(6, 4))
    plt.bar(["Math", "Science", "English"], subject_means,
            color=["blue", "green", "orange"])
    plt.title("Average Scores per Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Score")
    plt.show()

    # Plot 2: Student-wise comparison
    df.plot(x="Name", y=["Math", "Science", "English"],
            kind="bar", figsize=(8, 5))
    plt.title("Individual Student Performance")
    plt.xlabel("Student")
    plt.ylabel("Marks")
    plt.xticks(rotation=0)
    plt.show()

# ------------------------------------------------------------
# Main dashboard – menu driven integration
# ------------------------------------------------------------
def main():
    while True:
        print("\n" + "=" * 50)
        print("     SMART CAMPUS INFORMATION SYSTEM")
        print("=" * 50)
        print("1. Register Student & Grade Evaluation ")
        print("2. Course Enrollment ")
        print("3. Event Participation Analysis ")
        print("4. Search & Sort Student IDs ")
        print("5. Calculate Fees ")
        print("6. File Manager - Save & Report ")
        print("7. Directory Scanner ")
        print("8. Performance Analytics ")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_new_student()
        elif choice == "2":
            enroll_course_for_student()
        elif choice == "3":
            analyze_event_attendance()
        elif choice == "4":
            sort_and_find_id()
        elif choice == "5":
            fee_calculation_menu()
        elif choice == "6":
            handle_file_storage()
        elif choice == "7":
            scan_directory()
        elif choice == "8":
            performance_analysis()
        elif choice == "9":
            print("Exiting Smart Campus System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-9.")

if __name__ == "__main__":
    main()